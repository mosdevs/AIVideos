import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / '.edit-script-work'
JOBS = ROOT / 'src' / 'jobs'
snapshots = []
for folder in sorted(p for p in JOBS.iterdir() if p.is_dir() and (p/'script.txt').is_file()):
    raw = (folder/'script.txt').read_bytes()
    script = raw.decode('utf-8-sig').strip()
    ep = json.loads((folder/'episode.json').read_text(encoding='utf-8-sig'))
    paras = re.split(r'\n\s*\n', script)
    assert len(paras) == len(ep['beats']), (folder.name, len(paras), len(ep['beats']))
    scenes = []
    for pi, (para, beat) in enumerate(zip(paras, ep['beats']), 1):
        para = re.sub(r'\s+', ' ', para).strip()
        sentences = re.split(r'(?<=[.!?])\s+', para)
        if len(para.split()) >= 65 and len(sentences) >= 4:
            split = min(range(1, len(sentences)), key=lambda n: abs(len(' '.join(sentences[:n]).split())-len(para.split())/2))
            chunks = [' '.join(sentences[:split]), ' '.join(sentences[split:])]
        else:
            chunks = [para]
        for part, text in enumerate(chunks, 1):
            scenes.append(dict(id=f'S{len(scenes)+1:02}', paragraph=pi, part=part,
                beat=beat['name'], function=beat['function'], narration=text,
                purpose='', image='', edit='', overlay='None.'))
    data = dict(folder=folder.name, title=ep['title'], number=ep['number'], world=ep['world'],
        source_sha256=hashlib.sha256(raw).hexdigest(), source_words=len(script.split()),
        premise=ep['premise'], continuity=[], editorial_notes=[], priorities=[], scenes=scenes)
    (WORK/(folder.name+'.json')).write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    snapshots.append(dict(folder=folder.name, sha256=data['source_sha256'], scenes=len(scenes)))
(WORK/'source-snapshots.json').write_text(json.dumps(snapshots, indent=2)+'\n', encoding='utf-8')
print(json.dumps(snapshots, indent=2))
