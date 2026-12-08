import json,pathlib,re,math
p=pathlib.Path('src/jobs/100 Words a Day/.work/project/timing')
a=json.loads((p/'word-alignment.json').read_text(encoding='utf-8-sig')); verified=json.loads((p/'pcm-verification.json').read_text())
def norm(t):return re.sub(r'[^a-z0-9]','',t.lower())
sc={s['scene']:s for s in a['scenes']}
cues=[]
def cue(id,name,phrase):
 s=sc[id];words=s['words'];target=[norm(w) for w in phrase.split()];found=[]
 for i in range(len(words)-len(target)+1):
  if [norm(w['text']) for w in words[i:i+len(target)]]==target:
   found=words[i:i+len(target)];break
 if not found:raise ValueError((id,name,phrase))
 cues.append(dict(id=name,scene=id,phrase=phrase,start_seconds=found[0]['start_seconds'],end_seconds=found[-1]['end_seconds'],start_frame=math.ceil(found[0]['start_seconds']*30),min_confidence=min(w['confidence'] for w in found),method='local constrained acoustic alignment'))
for args in [
('S04','breakfast_utterance','The van arrives after lunch'),('S05','ledger_12','Twelve used eighty-eight remaining'),('S06','tram_utterance','Does this tram stop near the river market'),('S06','ledger_20','Twenty used altogether'),('S08','workshop_utterance','Thank you for keeping my place while I packed'),('S09','ledger_51','Thirty-one words bringing the total to fifty-one'),('S10','chair_utterance','The new place has room for your chair'),('S11','ledger_77','Seventy-seven used'),('S12','moving_utterance','Please take the narrow table upstairs first'),('S12','ledger_97','Ninety-seven used three remaining'),('S17','answered_writing','She answered in writing'),('S17','recorder_open','Then she opened the voice-message recorder and left it waiting'),('S18','press_record','She pressed record'),('S18','come','Come'),('S18','for','for'),('S18','tea','tea'),('S18','ledger_100','One hundred used'),('S18','send_message','She sent it'),('S21','ledger_stays_100','The ledger stayed at one hundred')]:cue(*args)
for id,name,description in [('S14','invitation_sent','Editable full invitation present from scene start per EditScript S14.'),('S16','key_question_answer','Editable already-sent spare-key question and answer present from scene start per EditScript S16; do not animate Nina speaking.')]:
 s=next(s for s in verified['scenes'] if s['scene']==id);cues.append(dict(id=name,scene=id,start_seconds=s['start_seconds'],start_frame=math.ceil(s['start_seconds']*30),method='verified scene boundary; static state explicitly directed by EditScript',note=description))
report=dict(voice_sha256=verified['voice_sha256'],duration_seconds=verified['audio']['duration_seconds'],fps=30,total_frames=math.ceil(verified['audio']['duration_seconds']*30),clip_count=math.ceil(math.ceil(verified['audio']['duration_seconds']*30)/900),cues=cues,scene_boundaries=verified['scenes'],notes=['All 22 CSV scene ranges independently verified sample-exact against final Voice.wav.','18 full-scene local constrained alignments available; full grammar did not reliably align S14/S15/S16/S22. For their static overlays use verified scene boundary as explicitly directed in EditScript; partial sentence alignments are diagnostic only.','Recognition timestamps carry acoustic-model uncertainty and are not manually heard word boundaries. Frames rounded forward to next 30fps frame.'])
(p/'cue-timings.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
for c in cues:print(c['id'],round(c['start_seconds'],6),c.get('start_frame'))
quote="Thank you for keeping my place while I packed. I will still be here on Mondays, and the spare drawer can hold somebody else's tools from the start of next week."
print('Workshop quote whitespace words:',len(quote.split()))
