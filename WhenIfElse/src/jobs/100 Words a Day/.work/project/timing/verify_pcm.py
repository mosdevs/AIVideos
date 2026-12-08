import wave, hashlib, csv, json, pathlib
job=pathlib.Path('src/jobs/100 Words a Day')
out=job/'.work/project/timing'; out.mkdir(exist_ok=True,parents=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with wave.open(str(job/'Voice.wav'),'rb') as w:
    params=w.getparams(); master=w.readframes(w.getnframes())
rows=list(csv.DictReader((job/'VoiceSegments/scene-timings.csv').open(encoding='utf-8-sig')))
scenes=[];pos=0; exact=True
for i,r in enumerate(rows):
    p=job/'VoiceSegments'/r['file']
    with wave.open(str(p),'rb') as w:
        sr=w.getframerate(); ch=w.getnchannels(); sw=w.getsampwidth(); n=w.getnframes(); raw=w.readframes(n)
    match=raw==master[pos*params.nchannels*params.sampwidth:(pos+n)*params.nchannels*params.sampwidth]
    errStart=float(r['start_seconds'])-pos/sr; errEnd=float(r['end_seconds'])-(pos+n)/sr
    scenes.append(dict(scene=r['scene'],start_sample=pos,end_sample=pos+n,start_seconds=pos/sr,end_seconds=(pos+n)/sr,csv_start_error_seconds=errStart,csv_end_error_seconds=errEnd,pcm_exact_match=match,sha256=digest(p)))
    exact &= match and abs(errStart)<1e-6 and abs(errEnd)<1e-6
    pos+=n
    if i<len(rows)-1:
        gap=int(.3*sr); silent=master[pos*2:(pos+gap)*2]==bytes(gap*2);scenes[-1]['following_gap_samples']=gap;scenes[-1]['following_gap_is_zero']=silent;exact &= silent;pos+=gap
report=dict(method='Independent PCM comparison: every normalized source sample and every 300 ms interscene gap matches Voice.wav; CSV checked against integer sample positions.',voice_sha256=digest(job/'Voice.wav'),audio=dict(sample_rate=params.framerate,channels=params.nchannels,sample_width_bytes=params.sampwidth,total_samples=params.nframes,duration_seconds=params.nframes/params.framerate),all_scenes_sample_exact=exact,total_sample_count_matches=pos==params.nframes,scenes=scenes,script_sha256=digest(job/'script.txt'),timings_csv_sha256=digest(job/'VoiceSegments/scene-timings.csv'))
(out/'pcm-verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='scenes'},indent=2))
