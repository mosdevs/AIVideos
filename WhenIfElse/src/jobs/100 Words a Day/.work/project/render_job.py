"""One owned, sequential HyperFrames render queue with safe promotion and persistence."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import time
import uuid

P = Path(__file__).resolve().parent
J = P.parent.parent
OUT = J / 'assets/vids'
ATTEMPTS = P / 'render-attempts'
NODE = Path('C:/Users/Administrator/AppData/Local/Programs/NodeJS/node-v26.14.0-win-x64/node.exe')
LAUNCHER = Path('C:/Users/Administrator/.codex/skills/hyperframes/scripts/plugin-cli.mjs')
CLI = Path('C:/Users/Administrator/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/hyperframes/bin/hyperframes.mjs')
FFBIN = Path('C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin')
TOTAL = 12371
PROGRESS = J / '.work/progress.json'
MANIFEST = J / 'clip-manifest.json'
FREEZE = P / 'export-fingerprints.json'

def utc(): return dt.datetime.now(dt.timezone.utc).isoformat()
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def save(path, data):
    temp=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    temp.write_text(json.dumps(data,indent=2),encoding='utf-8')
    os.replace(temp,path)
def source_state():
    paths=[P/'index.html',P/'hyperframes.json']+sorted((P/'compositions').glob('*.html'))+sorted(x for x in (P/'assets').rglob('*') if x.is_file())
    return {x.relative_to(P).as_posix():digest(x) for x in paths}
def log_event(message):
    print(f'{utc()} {message}',flush=True)
def main():
    OUT.mkdir(parents=True,exist_ok=True); ATTEMPTS.mkdir(parents=True,exist_ok=True)
    state=source_state()
    if FREEZE.exists():
        frozen=json.loads(FREEZE.read_text(encoding='utf-8'))
        if frozen['files']!=state: raise RuntimeError('Export source changed since freeze; preserving all outputs.')
    else:
        frozen={'created_utc':utc(),'files':state,'tool':{'hyperframes':'0.10.18','gsap':'3.15.0','node':'26.14.0','ffmpeg':'9.1','browser':'158.0.8127.88'}}
        save(FREEZE,frozen)
    source_hash=hashlib.sha256(json.dumps(state,sort_keys=True).encode()).hexdigest()
    previous=json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else None
    if previous and previous.get('export_source_sha256')!=source_hash: raise RuntimeError('Manifest belongs to different source; preserving outputs.')
    if any(OUT.glob('*.mp4')) and not previous: raise RuntimeError('Unidentified existing delivery MP4; preserving outputs.')
    progress=json.loads(PROGRESS.read_text(encoding='utf-8-sig'))
    manifest=previous or {'episode':'100 Words a Day','created_utc':utc(),'export_source_sha256':source_hash,'source_voice_sha256':digest(J/'Voice.wav'),'source_duration_seconds':412.3405416666667,'total_frames':TOTAL,'settings':{'width':1920,'height':1080,'fps':30,'quality':'delivery','interval_seconds':30,'workers':1},'clips':[]}
    progress.update(status='rendering',started_utc=utc(),export_source_sha256=source_hash)
    save(PROGRESS,progress); save(MANIFEST,manifest)
    env=dict(os.environ);env['PATH']=str(FFBIN)+os.pathsep+env.get('PATH','')
    try:
        for n in range(1,15):
            first=(n-1)*900;last=min(n*900,TOTAL);final=OUT/f'{n}.mp4'
            old=next((x for x in manifest['clips'] if x['number']==n),None)
            if final.exists():
                if old and old['status']=='validated' and digest(final)==old['sha256']:
                    log_event(f'REUSE validated {n}.mp4');continue
                raise RuntimeError(f'Output collision {final}; no overwrite authorized.')
            if source_state()!=state:raise RuntimeError('Source changed during queue; frozen render stopped.')
            token=uuid.uuid4().hex;temp=ATTEMPTS/f'clip-{n:02}-{token}.mp4';rlog=ATTEMPTS/f'clip-{n:02}-{token}.render.log';vlog=ATTEMPTS/f'clip-{n:02}-{token}.validation.log'
            command=[str(NODE),str(LAUNCHER),'--script',str(CLI),'render','--quality','delivery','--fps','30','--workers','1','--start',f'{first/30:.9f}','--end',f'{last/30:.9f}','--output',str(temp)]
            progress.update(active_clip=n,active_render_log=str(rlog),active_attempt=str(temp));save(PROGRESS,progress)
            log_event(f'RENDER {n}.mp4 [{first},{last}) {first/30:.6f}–{last/30:.6f}s')
            begun=time.monotonic()
            with rlog.open('xb') as log:
                process=subprocess.Popen(command,cwd=P,env=env,stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
                progress['render_pid']=process.pid;save(PROGRESS,progress)
                code=process.wait(timeout=2400)
            if code!=0 or not temp.exists():raise RuntimeError(f'Clip {n} render failed, exit {code}; {rlog}')
            log_event(f'VALIDATING {n}.mp4')
            with vlog.open('xb') as log:
                result=subprocess.run([sys.executable,str(P/'validate_clips.py'),str(temp),str(first),str(last)],cwd=P,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=600,creationflags=subprocess.CREATE_NO_WINDOW)
            if result.returncode!=0:raise RuntimeError(f'Clip {n} validation failed; {vlog}')
            lastline=vlog.read_text(encoding='utf-8').strip().splitlines()[-1]
            validated=json.loads(lastline);report=Path(validated['report']);data=json.loads(report.read_text(encoding='utf-8'))
            if data['status']!='validated' or data['start_frame']!=first or data['end_frame']!=last: raise RuntimeError('Wrong validation report or range.')
            if final.exists(): raise RuntimeError('Delivery collision before atomic promotion.')
            os.rename(temp,final)
            entry={'number':n,'filename':final.relative_to(J).as_posix(),'start_frame':first,'end_frame':last,'start_seconds':first/30,'end_seconds':last/30,'status':'validated','sha256':data['sha256'],'bytes':final.stat().st_size,'source_voice_sha256':manifest['source_voice_sha256'],'export_source_sha256':source_hash,'validation':str(report.relative_to(J)),'render_log':str(rlog.relative_to(J)),'video':next(x for x in data['probe']['streams'] if x['codec_type']=='video'),'audio':next(x for x in data['probe']['streams'] if x['codec_type']=='audio'),'render_validation_wall_seconds':time.monotonic()-begun}
            if old:manifest['clips'].remove(old)
            manifest['clips'].append(entry);manifest['updated_utc']=utc();save(MANIFEST,manifest)
            progress['expectedClips'][n-1].update(status='validated',output=str(final),validation=str(report));save(PROGRESS,progress)
            log_event(f'VALIDATED {n}.mp4 frames={last-first} bytes={final.stat().st_size}')
        progress.update(status='all_clips_validated',completed_utc=utc());save(PROGRESS,progress)
        log_event('ALL 14 CLIPS VALIDATED')
    except Exception as exc:
        progress.update(status='needs_attention',last_failure=str(exc),failure_utc=utc());save(PROGRESS,progress)
        log_event(f'FAILED: {exc}');return 1
    return 0
if __name__=='__main__':sys.exit(main())
