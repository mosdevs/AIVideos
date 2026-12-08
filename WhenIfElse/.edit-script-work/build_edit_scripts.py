"""Write the requested reviewable text plans; never modify narration sources."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / '.edit-script-work'
JOBS = ROOT / 'src' / 'jobs'

STYLE = (
    'Create one finished 16:9 cinematic 3D documentary reconstruction still. '
    'People are pale off-white glossy faceless mannequins with natural proportions, elongated oval heads, '
    'subtle molded contours, no visible eyes, mouth or hair, plausible hands and no exposed toy joints. '
    'Use textured matte fabric, grounded real-scale sets and props, contact shadows, controlled plastic reflections, '
    'motivated window or practical light, deep readable shadows and intentional photographic depth. '
    'Use age-appropriate proportions when the scene explicitly includes a child. '
    'For object inserts and diagrams omit irrelevant people. Render one fixed visible moment, not a collage or a camera move. '
    'Keep the scene\'s specific outfit, object and geography. Leave document faces and screen areas clean for exact editable type in post; '
    'do not bake captions, logos, watermarks or guessed small print into the image.'
)

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def validate(d):
    path = JOBS / d['folder'] / 'script.txt'
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == d['source_sha256'], f"Source changed: {d['folder']}"
    source = raw.decode('utf-8-sig')
    assert norm(' '.join(s['narration'] for s in d['scenes'])) == norm(source), f"Narration mismatch: {d['folder']}"
    ids = {s['id'] for s in d['scenes']}
    assert len(ids) == len(d['scenes'])
    assert d['continuity'] and d['editorial_notes'] and len(d['priorities']) >= 3, d['folder']
    for i, s in enumerate(d['scenes'], 1):
        assert s['id'] == f'S{i:02}', (d['folder'], s['id'])
        for key in ('narration','purpose','image','edit','overlay'):
            assert isinstance(s.get(key), str) and s[key].strip(), (d['folder'], s['id'], key)
        assert not re.search(r'\b(TODO|TBD|PLACEHOLDER)\b', s['image']+' '+s['edit'], re.I), (d['folder'],s['id'])
    for p in d['priorities']:
        assert p['scene'] in ids and p['reason'].strip(), (d['folder'],p)
    if d.get('best_excerpt'):
        assert d['best_excerpt']['start'] in ids and d['best_excerpt']['end'] in ids
        assert d['best_excerpt']['start'] <= d['best_excerpt']['end']

def build(d, ranked):
    lines = [d['title'], 'EDIT SCRIPT / IMAGE SCENE PLAN',
        f"Episode {d['number']:02} | World: {d['world']} | Source: script.txt | Prepared: December 7, 2026", '',
        'SCOPE AND TIMING',
        f"{len(d['scenes'])} visual scenes. The complete {d['source_words']}-word source narration is retained in its original order.",
        'This is a text-anchored visual edit plan. No voiceover, footage, SRT, VTT or aligned transcript was supplied in these folders. '
        'Scene numbers and paragraph references are editorial anchors, not audio timecodes. Align each exact narration passage to the final voiceover before cutting or exporting.',
        'yt-edit: timed DEAD / FILLER / REPEAT detection was not run because these are untimed authored scripts. '
        'No dead-air duration, speech-cut percentage, retake finding or measured final runtime is claimed. '
        'Retain natural breaths and deliberate reveal pauses when aligning real audio; do not cut a visual hold merely because no words are spoken.',
        '', 'STORY', d['premise'], '',
        'SCENES TO PRIORITIZE FOR CURIOSITY AND SHARING',
        'These selections are editorial hypotheses, not measured retention results or guaranteed viral scenes.']
    if d.get('hook_formula'):
        lines += ['Hook reading: '+d['hook_formula']]
    for p in d['priorities']:
        lines += [f"- {p['scene']} — {p['role']}: {p['reason']}"]
    if d.get('best_excerpt'):
        ex = d['best_excerpt']
        lines += [f"Contiguous highlight candidate: {ex['start']} through {ex['end']}. {ex['reason']}",
            'Excerpt length must be measured after audio alignment. Keep necessary rule, agency and outcome context; a highlighted passage is not automatically a finished standalone Short.']
    lines += ['', 'EDITORIAL DECISIONS'] + ['- '+x for x in d['editorial_notes']]
    lines += ['', 'IMAGE STYLE AND CONTINUITY',
        'Use this shared style block plus the relevant character/prop locks below and the individual scene IMAGE brief. '
        'The IMAGE field describes a still; EDIT describes later editorial work. OVERLAY text is added separately after generation.',
        STYLE, 'Visual references: ../../reference-assets/ImageGenerationStyle.md and ../../reference-assets/MANNEQUIN.md. '
        'These documents and their reference stills define the look; attach selected actual references when generating. '
        'No reference image inspection or generated-image approval is implied by this text plan.']
    lines += ['- '+x for x in d['continuity']]
    lines += [
        '- Keep framing consistent with the 16:9 delivery default. Use character/outfit references for related scenes; repeat the named character lock when sending each separate image request.',
        '- For any depicted past event, identify an illustrative reconstruction clearly. Do not turn a factual note, room audio trace, personal memory or dream into authenticated real-world footage.',
        '- One primary image per scene is listed below. Where EDIT calls for an internal close view, derive a clean crop from adequate source resolution or generate a matching insert from the same IMAGE brief and continuity locks.',
        '- Change crop or editable emphasis at the narrated discovery so a long passage need not remain visually static. Do not invent a camera orbit or a new viewpoint from a single flat image.',
        '- Keep the opening label A fictional case from The Else Archive readable. This plan adds no new spoken dialogue, music, sound effects or narration.',
        '', 'BEGIN COPY-READY SCENE HANDOFF',
    ]
    for s in d['scenes']:
        lines += ['', f"{s['id']} — {s['beat']} / part {s['part']}",
            f"SOURCE: script.txt paragraph {s['paragraph']} | Story function: {s['function']}",
            'PURPOSE: '+s['purpose'], 'NARRATION: '+s['narration'],
            'IMAGE: '+s['image'], 'EDIT: '+s['edit'], 'OVERLAY (editable, not generated into image): '+s['overlay']]
    lines += ['', 'END COPY-READY SCENE HANDOFF', '', 'YT-VIRAL RESEARCH BASIS',
        'Public listing snapshot: December 7, 2026. Sample: 30 latest listed DUST videos and 30 latest listed What If videos. '
        'Approximate sampled medians: DUST 154,000 views; What If 380,000 views. '
        'Each multiple below is displayed views divided by that same channel\'s sample median; rounded public counts and unequal upload ages limit comparisons. '
        'These are adjacent formats, not tested matches for this channel.']
    for i, r in enumerate(ranked['outliers'][:5], 1):
        lines += [f"{i}. {r['title']} — {r['channel']} — about {r['multiple']:.2f}x; title formula: {r['formula']}. {r['url']}"]
    lines += [
        'Ranks 4 and 5 tie at the precision of the displayed counts. Formula labels are title-pattern judgments, not explanations of why the videos performed. '
        'Unclassified means the tool found no matching formula; it does not mean the title lacks a creative structure.',
        'One shared observable structure: a single speculative subject or curiosity thread in the packaging. '
        'Listings do not establish common scene structure, editing rhythm, CTR or viewer retention. '
        'The feasible adaptation here is one ordinary artifact, one impossible rule and one human cost, followed to the existing character choice. '
        'Use the scene priorities above as tests of that creative approach.',
        'Full method, linked sample, saved-evidence paths and limitations: ../EDIT_RESEARCH.md.',
        '', 'COPY-READY IMAGE REQUEST TEMPLATE', '```text',
        'Create one image for [SCENE ID]. Apply the IMAGE STYLE block, the named character/outfit/prop locks, and this scene\'s IMAGE brief. '
        'Produce one fixed 16:9 still. Leave exact document/screen text for editable overlays in post. '
        'Use the NARRATION for context only; do not put narration or EDIT camera instructions into the picture.',
        '```', 'ship it, or change it?', '']
    return '\n'.join(lines)

def main():
    ranked = json.loads((WORK/'viral-ranked.json').read_text(encoding='utf-8-sig'))
    snapshots = json.loads((WORK/'source-snapshots.json').read_text(encoding='utf-8'))
    plans = [json.loads((WORK/(r['folder']+'.json')).read_text(encoding='utf-8')) for r in snapshots]
    for d in plans:
        validate(d)
    # Validate the entire batch before creating a requested deliverable.
    for d in plans:
        (JOBS/d['folder']/'EditScript.txt').write_text(build(d,ranked),encoding='utf-8')
    report = (WORK/'VIRAL_RESEARCH.md').read_text(encoding='utf-8')
    report = report.replace('Saved alongside this report:', 'Saved evidence archive at `../../.edit-script-work/` relative to this report:')
    (JOBS/'EDIT_RESEARCH.md').write_text(report,encoding='utf-8')
    result = dict(files=len(plans), scenes=sum(len(d['scenes']) for d in plans),
        source_narration_unchanged=True, full_narration_coverage=True,
        source_audio_timecodes=False, reports=[dict(folder=d['folder'],scenes=len(d['scenes']),file=str(JOBS/d['folder']/'EditScript.txt')) for d in plans])
    (WORK/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__ == '__main__':
    main()
