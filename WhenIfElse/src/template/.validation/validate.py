"""Local fixture verification; no production files are changed."""
import json, subprocess, pathlib, hashlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent
FFMPEG = r'C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin/ffmpeg.exe'
FFPROBE = r'C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin/ffprobe.exe'

def run(args):
    return subprocess.run(args, check=True, capture_output=True).stdout

def inspect(name, frames, frequency):
    path = ROOT/name
    meta = json.loads(run([FFPROBE,'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(path)]))
    v = next(x for x in meta['streams'] if x['codec_type']=='video')
    a = next(x for x in meta['streams'] if x['codec_type']=='audio')
    assert (v['width'],v['height'])==(1920,1080)
    assert v['r_frame_rate']==v['avg_frame_rate']=='30/1'
    assert int(v['nb_read_frames'])==frames
    run([FFMPEG,'-v','error','-i',str(path),'-f','null','-'])
    audio = np.frombuffer(run([FFMPEG,'-v','error','-ss','0.1','-i',str(path),'-t','0.5','-vn','-ac','1','-ar','48000','-f','f32le','-']),dtype=np.float32)
    peak = np.fft.rfftfreq(len(audio),1/48000)[np.abs(np.fft.rfft(audio)).argmax()]
    assert abs(peak-frequency)<3,(peak,frequency)
    for label, t in [('first',0),('middle',frames/60),('last',(frames-1)/30)]:
        target=ROOT/f'{path.stem}-{label}.png'
        if not target.exists():
            run([FFMPEG,'-v','error','-ss',str(t),'-i',str(path),'-frames:v','1','-n',str(target)])
    return {'file':name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'video':v,'audio':a,'format':meta['format'],'dominant_test_frequency_hz':peak,'decode':'pass'}

results = []
for name,frames,frequency in [('representative-30s.mp4',900,440),('range-30-31.mp4',30,880),('range-29-31.mp4',60,440)]:
    if (ROOT/name).exists():
        results.append(inspect(name,frames,frequency))
(ROOT/'validation-results.json').write_text(json.dumps(results,indent=2))
print(json.dumps([{'file':r['file'],'frames':r['video']['nb_read_frames'],'frequency':r['dominant_test_frequency_hz'],'decode':r['decode']} for r in results]))
