"""Build the editable episode from frozen local plates; no dependencies are installed."""
from pathlib import Path
import csv, json, math, re, shutil, hashlib, html, textwrap
import numpy as np

P=Path(__file__).resolve().parent
J=P.parent.parent
SRC=J.parent.parent
HF=Path('C:/Users/Administrator/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/hyperframes')
for d in ['assets/pics','assets/audio','assets/fonts','assets/lib','assets/sfx','compositions','logs','snapshots','renders']:
    (P/d).mkdir(parents=True,exist_ok=True)
for n in range(1,21): shutil.copy2(J/f'assets/pics/{n}.jpg',P/f'assets/pics/{n}.jpg')
shutil.copy2(J/'Voice.wav',P/'assets/audio/Voice.wav')
shutil.copy2(HF/'dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js',P/'assets/lib/gsap.min.js')
fontdir=HF/'dist/skills/hyperframes/assets/frame-presets/code-editorial/fonts'
for weight in [400,700]:
    candidate=list(fontdir.glob(f'Inter-{weight}.woff2'))
    if candidate: shutil.copy2(candidate[0],P/f'assets/fonts/Inter-{weight}.woff2')
    else: shutil.copy2(SRC/f'template/assets/fonts/Inter-{weight}.woff2',P/f'assets/fonts/Inter-{weight}.woff2')
for name in ['click-soft','key-press','typing','notification']:
    shutil.copy2(Path('C:/Users/Administrator/.codex/skills/media-use/audio/assets/sfx')/f'{name}.mp3',P/f'assets/sfx/{name}.mp3')

rows=list(csv.DictReader((J/'VoiceSegments/scene-timings.csv').open(encoding='utf-8-sig')))
audit=json.loads((P/'visual-audit/image-inspection.json').read_text(encoding='utf-8'))
mapping=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,14,16,16,17,18,19,20]
total=math.ceil(412.3405416666667*30)
starts=[math.ceil(float(r['start_seconds'])*30-1e-6)/30 for r in rows]
ends=starts[1:]+[total/30]

def words_for(i):
    f=P/f'timing/S{i:02}-aligned.json'
    return json.loads(f.read_text(encoding='utf-8-sig')).get('words',[]) if f.exists() else []
def cue(i,phrase,default=None):
    norm=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
    ws=words_for(i); q=[norm(w) for w in phrase.split()]
    for k in range(len(ws)-len(q)+1):
        if [norm(w['text']) for w in ws[k:k+len(q)]]==q:
            return math.ceil(ws[k]['start_seconds']*30-1e-6)/30-starts[i-1]
    return default if default is not None else 0

def matrix(pts,w=600,h=900):
    # Homography keeps editable HTML in the photographed plane without new viewpoints.
    xy=[(0,0),(w,0),(w,h),(0,h)]; a=[];b=[]
    for (x,y),(u,v) in zip(xy,pts):
        a.extend([[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]])
        b.extend([u,v])
    z=np.linalg.solve(np.array(a),np.array(b)); aa,bb,c,d,e,f,g,hh=z
    return ','.join(f'{v:.9f}' for v in [aa,d,0,g,bb,e,0,hh,0,0,1,0,c,f,0,1])

def plane(img,key,lines,phone=False,size=42,thumbnail=False):
    pts=audit['planes'][str(img)][key]['normalized_tl_tr_br_bl']
    pts=[(x*1920,y*1080) for x,y in pts]
    txt=''; y=85
    for line in lines:
        for part in textwrap.wrap(line,24 if phone else 23) or ['']:
            txt+=f'<text data-layout-allow-overlap="true" x="45" y="{y}" font-size="{size}" fill="{ "#f4f3ee" if phone else "#34312b"}">{html.escape(part)}</text>'
            y+=size*1.45
        y+=22
    bg='<rect width="600" height="900" rx="18" fill="#171b21"/>' if phone else ''
    if thumbnail:
        txt+='<svg x="45" y="640" width="510" height="220" viewBox="1604 882 316 206" preserveAspectRatio="xMidYMid slice"><image href="assets/pics/7.jpg" width="2752" height="1536" /></svg>'
    return f'<div class="surface" style="transform:matrix3d({matrix(pts)});"><svg width="600" height="900" viewBox="0 0 600 900" style="font-family:Inter,sans-serif" role="img" aria-label="{html.escape(" / ".join(lines))}">{bg}{txt}</svg></div>'

def card(i,id,content,start=0,end=None,kind='label'):
    duration=(end if end is not None else ends[i-1]-starts[i-1])-start
    return f'<div id="s{i:02}-{id}" class="clip {kind}" data-start="{start:.6f}" data-duration="{duration:.6f}" data-track-index="2" data-hold="true"><div class="card-body">{content}</div></div>'
def lines(eyebrow,body):return f'<span class="eyebrow">{eyebrow}</span><div class="copy">{body}</div>'

css='''@font-face{font-family:Inter;src:url('assets/fonts/Inter-400.woff2');font-weight:400}@font-face{font-family:Inter;src:url('assets/fonts/Inter-700.woff2');font-weight:700}#root{position:absolute;inset:0;background:#151719;color:#fff;font-family:Inter,sans-serif;overflow:hidden}.plate-group{position:absolute;inset:0;transform-origin:50% 50%}.plate{position:absolute;width:1920px;height:1080px;object-fit:cover}.surface{position:absolute;left:0;top:0;width:600px;height:900px;transform-origin:0 0;pointer-events:none}.label,.quote,.reveal{position:absolute;left:192px;bottom:114px;max-width:1510px;z-index:5}.card-body{background:rgba(14,17,22,.94);padding:24px 34px 28px;border-left:4px solid #bd4343;box-sizing:border-box}.eyebrow{display:block;color:#eea19a;font-size:25px;font-weight:700;letter-spacing:2.5px;margin-bottom:11px}.copy{font-size:39px;line-height:1.28;letter-spacing:-.5px}.label .copy{font-size:42px}.fiction{position:absolute;left:192px;top:110px;font-size:30px;padding:16px 24px;background:rgba(14,17,22,.92);border-left:4px solid #bd4343;z-index:7}.reveal{bottom:142px;left:1140px;width:570px}.reveal .copy{font-size:62px;font-weight:700}.reveal .num{color:#eea19a;font-size:28px;display:inline-block;width:55px}.reveal .word{margin:12px 0}.ledger-callout{font-variant-numeric:tabular-nums}.quote{max-width:1510px}.quote .copy{font-size:37px}.small{font-size:29px}.cross{position:absolute;left:167px;bottom:120px;width:11px;height:11px;border-left:1px solid #bd4343;border-top:1px solid #bd4343}'''

story=[]; hosts=[]
for i,r in enumerate(rows,1):
    sid=f's{i:02}'; img=mapping[i-1]; duration=ends[i-1]-starts[i-1]; surfaces=''; graphics=''; extra=''
    if i==1:
        surfaces=plane(img,'ledger_right',['SPOKEN WORDS','97 / 100','3 remaining'],size=55)+plane(img,'phone',['Voice message','00:00','Ready to record'],True)
        graphics=f'<div id="{sid}-fiction" class="clip fiction" data-start="0" data-duration="{duration}" data-track-index="3">A fictional case from The Else Archive</div>'+card(i,'total',lines('TODAY’S SPOKEN WORDS','97/100 &nbsp; · &nbsp; 3 WORDS LEFT'))
    if i==3:
        surfaces=plane(img,'phone',['Nina → Father','Moving day','The practical details are all here.','Text • sign • prepared voice'],True)+plane(img,'notepad',['MOVING DAY','Table','Boxes','Keys'])
        graphics=card(i,'free',lines('OTHER WAYS TO COMMUNICATE','WRITING REMAINS UNLIMITED'))
    quotes={4:[('The van arrives after lunch.', 'The van'),('Please leave the little table for me.','Please leave')],6:[('Does this tram stop near the river market?','Does this')],8:[('Thank you for keeping my place while I packed.','Thank you'),("I will still be here on Mondays, and the spare drawer can hold somebody else’s tools from the start of next week.",'I will')],10:[('The new place has room for your chair.','The new place'),('I know you do not want to move.','I know'),('You can visit without deciding anything about the house today.','You can visit')],12:[('Please take the narrow table upstairs first.','Please take'),('The chair can stay downstairs until my father decides where he wants it.','The chair can')]}
    if i in quotes:
        qs=quotes[i]
        for k,(q,phrase) in enumerate(qs):
            a=cue(i,phrase);b=cue(i,qs[k+1][1]) if k+1<len(qs) else duration
            if i==6:b=cue(i,'Eight words',duration)
            if i==12 and k==1:b=cue(i,'Twenty words',duration)
            graphics+=card(i,f'utterance-{k}',lines('CHOSEN LIVE WORDS',q),a,b,'quote')
    if i==5:
        surfaces=plane(img,'ledger_left',['SPOKEN WORDS','12 / 100','88 remaining'],size=55)+plane(img,'label',['Nina','Narrow table'],size=60)
        graphics=card(i,'total',lines('THE LEDGER','12 USED &nbsp; / &nbsp; 88 REMAINING'),cue(i,'Twelve used'))
    if i==6:
        surfaces=plane(img,'route_sign',['ROUTE SIGN','River market','Stop information'],size=53)
        graphics+=card(i,'total',lines('8 WORDS','20 USED'),cue(i,'Eight words'))
    if i==7:
        surfaces=plane(img,'phone',['Nina → Father','KEY COLLECTED','Boxes can wait.','The long written plan is sent.'],True,thumbnail=True)
        graphics=card(i,'free',lines('PHOTO + TEXT','NO SPOKEN WORDS'))
    if i==9:
        surfaces=plane(img,'ledger_right',['SPOKEN WORDS','51 / 100'],size=60)+plane(img,'storage_plan',['STORAGE PLAN','Mondays: Nina','Spare drawer: available next week','Detailed plan stays here.'],size=39)
        graphics=card(i,'total',lines('THE WORKSHOP','31 WORDS &nbsp; / &nbsp; 51 USED'))
    if i==11:
        surfaces=plane(img,'ledger_right',['77 / 100','23 remaining'],size=55)+plane(img,'reply_one',['I understand.'],size=68)+plane(img,'reply_two',['The chair is comfortable where it is.'],size=52)
        graphics=card(i,'total',lines('THE LEDGER','77 USED &nbsp; / &nbsp; 23 REMAINING'))
    if i==12:
        surfaces=plane(img,'address_sheet',['NINA’S FLAT','Address + access','Narrow table upstairs first'],size=52)+plane(img,'ledger',['97 / 100'],size=80)
        graphics+=card(i,'total',lines('20 WORDS','97 USED &nbsp; / &nbsp; 3 REMAINING'),cue(i,'Twenty words'))
    if i in [14,16]:
        pl=['Nina → Father','The flat is ready.','Route and door number supplied.','Spare-key arrangement and kettle location supplied.','I can meet you at the tram stop.','Read aloud available'] if i==14 else ['Father → Nina','Does the spare key work?','Nina → Father','Yes. The spare key works.','Sent in writing','Recorder: 00:00']
        surfaces=plane(img,'phone',pl,True,size=38)
        graphics=card(i,'written',lines('SENT IN WRITING' if i==14 else 'SILENT REHEARSAL','TEXT INVITATION SENT' if i==14 else 'NO WORDS SPENT'))
    if i in [17,18]:
        # Identical physical framing for the unbroken S17→S18 plate; UI alone changes.
        pl=['Nina → Father','Written invitation sent','VOICE MESSAGE','00:00','●  Ready to record']
        surfaces=plane(img,'phone',pl,True,size=43)
        if i==17:graphics=card(i,'remaining',lines('RECORDER WAITING','3 WORDS REMAIN'))
        else:
            a=cue(i,'Come');b=cue(i,'for tea');c=cue(i,'tea');send=cue(i,'She sent',9)
            graphics='<div class="reveal">'+''.join(card(i,f'word-{k}',f'<div class="copy word"><span class="num">{98+k}</span>{word}</div>',t,None,'word-row') for k,(word,t) in enumerate([('COME',a),('FOR',b),('TEA',c)]))+'</div>'
            # Same perspective screen, visibly replaced at send cue. No screen-derived speech.
            extra=f'<div id="{sid}-recorded" class="sent">'+plane(img,'phone',['Nina → Father','Written invitation sent','VOICE MESSAGE','●  Recording','▂ ▅ ▃ ▆ ▂ ▄'],True,size=43)+'</div>'
            extra+=f'<div id="{sid}-sent" class="sent">'+plane(img,'phone',['Nina → Father','Written invitation sent','VOICE MESSAGE SENT','▸  ▂ ▅ ▃ ▆ ▂ ▄','Come for tea.'],True,size=43)+'</div>'
            surfaces+=extra
    if i==20:
        surfaces=plane(img,'question_slip',['Where shall I put the cushion?'],size=54)
    if i==21:
        surfaces=plane(img,'ledger_left',['100 / 100'],size=80)
        graphics=card(i,'total',lines('THE LEDGER','100/100'))
    if i==22:
        surfaces=plane(img,'ledger_left',['THE DAY’S WORDS','Breakfast  12','Tram  + 8  = 20','Workshop  + 31  = 51'],size=41)+plane(img,'ledger_right',['House  + 26  = 77','Movers  + 20  = 97','Tea  + 3  = 100','100 / 100'],size=44)+plane(img,'phone',['Nina ↔ Father','The written exchange continues.'],True)
        graphics=card(i,'sum',lines('SIX CHOSEN EXCHANGES','12 + 8 + 31 + 26 + 20 + 3 = 100'))
    moves={2:(1,1.08,-26,-15),3:(1,1.1,20,0),4:(1,1.06,0,0),6:(1,1.08,-30,0),7:(1,1.1,10,-15),8:(1,1.08,-12,-22),9:(1,1.08,-15,12),10:(1,1.07,-20,-15),12:(1,1.06,-18,0),14:(1,1.1,22,0),16:(1.14,1.14,30,0),20:(1,1.07,14,0)}
    s0,s1,x,y=moves.get(i,(1,1,0,0))
    motion=f"tl.fromTo('#{sid}-plate',{{scale:{s0},x:0,y:0}},{{scale:{s1},x:{x},y:{y},duration:{max(1,duration-2)},ease:'sine.inOut'}},0);"
    if i==16:motion=f"tl.set('#{sid}-plate',{{scale:1.14,x:30,y:0}},0);"
    if i==18:motion+=f"tl.fromTo('#{sid}-recorded',{{opacity:0}},{{opacity:1,duration:0.001}}, {cue(i,'pressed',.46):.6f});tl.fromTo('#{sid}-sent',{{opacity:0}},{{opacity:1,duration:0.001}}, {send:.6f});"
    scene=f'''<template><style>{css}</style><div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080"><div id="{sid}-plate" class="plate-group" data-layout-allow-overflow="true"><img id="{sid}-image" class="plate" src="assets/pics/{img}.jpg" data-var-src="plate-{i}" />{surfaces}</div>{graphics}</div><script>const tl=gsap.timeline({{paused:true}});{motion}window.__timelines['{sid}']=tl;</script></template>'''
    (P/f'compositions/{sid}.html').write_text(scene,encoding='utf-8')
    hosts.append(f'<section id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{starts[i-1]:.9f}" data-duration="{duration:.9f}" data-width="1920" data-height="1080" data-track-index="0" data-track-kind="graphics" data-hold="true"></section>')
    story.append(dict(scene=f'S{i:02}',image=f'assets/pics/{img}.jpg',start=starts[i-1],end=ends[i-1],narration=r['narration'],motion=dict(scale_start=s0,scale_end=s1,x=x,y=y),continuity='Fixed supplied viewpoint; Nina blue/tan, father charcoal; table moves, original chair stays; cushion visits.',lighting='Preserved supplied light',focus='Preserved optical focus; editable registered surfaces and readable callouts',continuing_action='S17/S18 same static plate; cuts follow narration, independent of export boundaries'))

sfx=[('click-soft',104.7,.15),('typing',236.4,.09),('click-soft',292.510542,.11),('click-soft',311.090542,.16),('click-soft',323.233333,.12)]
audio=f'<audio id="narration" class="clip" src="assets/audio/Voice.wav" data-start="0" data-duration="412.340541666667" data-track-index="4" data-volume="1"></audio>'
for n,(name,t,v) in enumerate(sfx):
    d={'typing':1.5,'notification':2.46}.get(name,.37)
    audio+=f'<audio id="sfx-{n}" class="clip" src="assets/sfx/{name}.mp3" data-start="{t}" data-duration="{d}" data-track-index="5" data-volume="{v}" data-fade-out="0.08"></audio>'
root=f'''<!doctype html><html><head><meta charset="utf-8"><title>100 Words a Day — The Else Archive</title><style>html,body{{margin:0;width:1920px;height:1080px;background:#111;overflow:hidden}}#root{{position:relative;width:1920px;height:1080px}}</style><script src="assets/lib/gsap.min.js"></script></head><body><main id="root" data-composition-id="main" data-start="0" data-duration="{total/30}" data-width="1920" data-height="1080" data-fps="30">{''.join(hosts)}{audio}</main><script>window.__timelines=window.__timelines||{{}};window.__timelines.main=gsap.timeline({{paused:true}});</script></body></html>'''
(P/'index.html').write_text(root,encoding='utf-8')
(P/'hyperframes.json').write_text(json.dumps(dict(name='100 Words a Day',skill='hyperframes',runtime='0.10.18',template='supplied-image/1.0.0'),indent=2))
(P/'storyboard.json').write_text(json.dumps(story,indent=2))
(J/'.work/storyboard.json').write_text(json.dumps(story,indent=2))
(P/'STORYBOARD.md').write_text('# 100 Words a Day\n\n'+ '\n\n'.join(f"{s['scene']} · {s['start']:.3f}–{s['end']:.3f}s · {s['image']}\n\n{s['narration']}" for s in story),encoding='utf-8')
(P/'SPEC.md').write_text('''# Production specification\n\n1920×1080, constant 30 fps. 12,371 frames; narration 412.340541667 seconds. A single paused master with 22 scene hosts; numbered 900-frame intervals. Full plate viewpoints stay fixed. Intentional still holds in the edit plan are retained. Maximum crop scale 1.14. All assets local. No new character motion, viewpoint, spoken material, or music. Supplied Voice.wav copied byte-for-byte. Added authorized bundled UI effects sit below narration.\n\nBanned: fake parallax, orbiting stills, automatic export-boundary fades, generated lettering, decorative glitches, invented extra speech, midnight countdown.\n\nEditable screen/page text uses perspective registrations measured from the supplied plates; consequential text also has a title-safe documentary transcription. Exact six spoken utterances retained. Opening fiction label retained. Come/for/tea reveal follows acoustic word onsets.\n''',encoding='utf-8')
inputs=[J/'Voice.wav',J/'script.txt',J/'EditScript.txt',J/'VoiceSegments/scene-timings.csv',SRC/'AGENTS.md',SRC/'CHANNEL.md',SRC/'reference-assets/MANNEQUIN.md',SRC/'reference-assets/ImageGenerationStyle.md']+[J/f'assets/pics/{i}.jpg' for i in range(1,21)]
frozen=[dict(path=str(f.relative_to(SRC)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size) for f in inputs]
(P/'input-fingerprints.json').write_text(json.dumps(frozen,indent=2))
(J/'.work/progress.json').write_text(json.dumps(dict(status='authoring',totalFrames=total,clipCount=math.ceil(total/900),settings=dict(width=1920,height=1080,fps=30,quality='delivery'),expectedClips=[dict(number=n+1,startFrame=n*900,endFrame=min(total,(n+1)*900),status='pending') for n in range(math.ceil(total/900))]),indent=2))
print(json.dumps(dict(scenes=22,totalFrames=total,duration=total/30,clips=math.ceil(total/900),project=str(P))))
