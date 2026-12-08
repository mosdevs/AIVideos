"""Rerender only the two ranges touched by the approved recording-cue repair."""
from pathlib import Path
import datetime as dt,hashlib,json,os,subprocess,sys,uuid,time,shutil
P=Path(__file__).resolve().parent;J=P.parent.parent;OUT=J/'assets/vids';ATT=P/'render-attempts';VAL=P/'validation';ARCH=P/'superseded-valid'
NODE=Path('C:/Users/Administrator/AppData/Local/Programs/NodeJS/node-v26.14.0-win-x64/node.exe');LAUNCH=Path('C:/Users/Administrator/.codex/skills/hyperframes/scripts/plugin-cli.mjs');CLI=Path('C:/Users/Administrator/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/hyperframes/bin/hyperframes.mjs');PY=Path('C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe')
os.environ['PATH']='C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin;'+os.environ.get('PATH','')
def utc():return dt.datetime.now(dt.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def state():
 xs=[P/'index.html',P/'hyperframes.json']+sorted((P/'compositions').glob('*.html'))+sorted(x for x in (P/'assets').rglob('*') if x.is_file())
 return {x.relative_to(P).as_posix():sha(x) for x in xs}
def save(p,d):
 q=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp');q.write_text(json.dumps(d,indent=2),encoding='utf-8');os.replace(q,p)
def main():
 manifest_path=J/'clip-manifest.json';progress_path=J/'.work/progress.json';freeze_path=P/'export-fingerprints.json'
 manifest=json.loads(manifest_path.read_text(encoding='utf-8-sig'));progress=json.loads((P/'pre-repair-progress.json').read_text(encoding='utf-8-sig'))
 ARCH.mkdir(parents=True,exist_ok=True);ATT.mkdir(exist_ok=True);VAL.mkdir(exist_ok=True)
 src=state();src_hash=hashlib.sha256(json.dumps(src,sort_keys=True).encode()).hexdigest();freeze={'created_utc':utc(),'files':src,'tool':{'hyperframes':'0.10.18','gsap':'3.15.0','node':'26.14.0','ffmpeg':'9.1','browser':'158.0.8127.88'},'note':'Approved SFX cue adjustment; only ranges 10 and 11 rerendered.'};save(freeze_path,freeze)
 old_hash=manifest.get('export_source_sha256'); manifest.setdefault('repairs',[]).append({'time_utc':utc(),'reason':'Moved UI click from silent rehearsal to recorder-open; aligned record click to acoustic press-record cue.','affected_clips':[10,11],'previous_export_source_sha256':old_hash,'export_source_sha256':src_hash,'status':'in_progress'});manifest['export_source_sha256']=src_hash;save(manifest_path,manifest)
 progress['status']='repairing';progress['repair']={'clips':[10,11],'reason':'SFX cue alignment'};save(progress_path,progress)
 for n in [10,11]:
  first=(n-1)*900;last=n*900;final=OUT/f'{n}.mp4';old=next(x for x in manifest['clips'] if x['number']==n)
  if not final.is_file() or sha(final)!=old['sha256']:raise RuntimeError(f'Existing {n}.mp4 differs from its validated manifest; preserve and stop.')
  token=uuid.uuid4().hex;temp=ATT/f'clip-{n:02}-repair-{token}.mp4';rlog=ATT/f'clip-{n:02}-repair-{token}.render.log';vlog=ATT/f'clip-{n:02}-repair-{token}.validation.log'
  cmd=[str(NODE),str(LAUNCH),'--script',str(CLI),'render','--quality','delivery','--fps','30','--workers','1','--start',f'{first/30:.9f}','--end',f'{last/30:.9f}','--output',str(temp)]
  print(f'RENDER repair {n}.mp4 frames [{first},{last})',flush=True)
  with rlog.open('xb') as log:
   proc=subprocess.Popen(cmd,cwd=P,stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW);progress['repair']['active_pid']=proc.pid;progress['repair']['active_clip']=n;save(progress_path,progress);code=proc.wait(timeout=2400)
  if code or not temp.exists():raise RuntimeError(f'Repair render {n} failed exit {code}, {rlog}')
  with vlog.open('xb') as log:vr=subprocess.run([str(PY),str(P/'validate_clips.py'),str(temp),str(first),str(last)],cwd=P,stdout=log,stderr=subprocess.STDOUT,timeout=600,creationflags=subprocess.CREATE_NO_WINDOW)
  if vr.returncode:raise RuntimeError(f'Repair validation {n} failed, {vlog}')
  lastline=vlog.read_text(encoding='utf-8').strip().splitlines()[-1];result=json.loads(lastline);report=Path(result['report']);data=json.loads(report.read_text(encoding='utf-8'))
  if data['status']!='validated' or data['start_frame']!=first or data['end_frame']!=last:raise RuntimeError(f'Repair validation report {n} mismatch.')
  backup=ARCH/f'{n}-pre-sfx-repair-{old["sha256"][:12]}.mp4'
  if backup.exists() or sha(final)!=old['sha256']:raise RuntimeError(f'Validated backup collision or changed source for {n}.')
  shutil.copy2(final,backup)
  if sha(backup)!=old['sha256']:raise RuntimeError(f'Preserved backup checksum mismatch for {n}.')
  os.replace(temp,final)
  manifest.setdefault('superseded_outputs',[]).append({'filename':old['filename'],'backup':str(backup.relative_to(J)),'sha256':old['sha256'],'reason':'Superseded after authorized SFX cue correction; original preserved.'})
  new={'number':n,'filename':final.relative_to(J).as_posix(),'start_frame':first,'end_frame':last,'start_seconds':first/30,'end_seconds':last/30,'status':'validated','sha256':data['sha256'],'bytes':final.stat().st_size,'source_voice_sha256':manifest['source_voice_sha256'],'export_source_sha256':src_hash,'validation':str(report.relative_to(J)),'render_log':str(rlog.relative_to(J)),'video':next(x for x in data['probe']['streams'] if x['codec_type']=='video'),'audio':next(x for x in data['probe']['streams'] if x['codec_type']=='audio'),'repair':'sound-effect cue correction'}
  manifest['clips']=[new if x['number']==n else x for x in manifest['clips']];manifest['updated_utc']=utc();save(manifest_path,manifest)
  progress['expectedClips'][n-1].update(status='validated',output=str(final),validation=str(report));save(progress_path,progress)
  print(f'VALIDATED repair {n}.mp4 frames=900 sha256={data["sha256"]}',flush=True)
 manifest['repairs'][-1]['status']='complete';manifest['repairs'][-1]['completed_utc']=utc();manifest['repairs'][-1]['superseded_backups']=[f'assets/vids/{n}.mp4 → {n}-pre-sfx-repair' for n in [10,11]];save(manifest_path,manifest)
 progress['status']='all_clips_validated';progress.pop('repair',None);save(progress_path,progress);print('REPAIR COMPLETE: clips 10 and 11 validated; all other clip hashes retained.',flush=True)
if __name__=='__main__':
 try:main()
 except Exception as e:
  print(f'NEEDS_ATTENTION: {e}',file=sys.stderr,flush=True)
  try:
   p=J/'.work/progress.json';d=json.loads(p.read_text(encoding='utf-8-sig'));d['status']='needs_attention';d['last_failure']=str(e);save(p,d)
  except Exception:pass
  sys.exit(1)
