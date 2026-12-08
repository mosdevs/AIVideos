"""Build reviewable scripts and notes from authored episode files. No media production."""
from pathlib import Path
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
HOOKSCORE = Path('C:/Users/Administrator/.codex/skills/yt-script/hookscore.py')

def words(text):
    return re.findall(r"\b[\w]+(?:['’\-][\w]+)*\b", text)

def clock(seconds):
    seconds = round(seconds)
    return f'{seconds // 60}:{seconds % 60:02d}'

def build(path):
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    folder = path.parent
    assert folder.name == data['keyword'], (path, 'keyword mismatch')
    assert len(data['hooks']) == 5, (path, 'five hooks required')
    hooks = [h['text'].strip() for h in data['hooks']]
    assert len(set(hooks)) == 5
    assert all('\n' not in h for h in hooks)
    (folder / 'hooks.txt').write_text('\n'.join(hooks) + '\n', encoding='utf-8')
    result = subprocess.run([sys.executable, '-X', 'utf8', str(HOOKSCORE), '--json', str(folder / 'hooks.txt')], capture_output=True, text=True, encoding='utf-8', check=True)
    scored = json.loads(result.stdout)
    (folder / 'hook-scores.json').write_text(json.dumps(scored, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    winning = scored[0]['hook']
    beats = []
    for beat in data['beats']:
        beat = dict(beat)
        beat['narration'] = beat['narration'].replace('[HOOK]', winning).strip()
        for key in ['name','function','narration','on_screen','sound','continuity','production']:
            assert beat.get(key), (path, key)
        assert '[' not in beat['narration'] and 'TODO' not in beat['narration']
        beats.append(beat)
    assert '[HOOK]' in data['beats'][0]['narration']
    narration = '\n\n'.join(b['narration'] for b in beats)
    (folder / 'script.txt').write_text(narration + '\n', encoding='utf-8')
    count = len(words(narration))
    spoken = count / 150 * 60
    pauses = sum(b.get('pause_seconds', 0) for b in beats)
    rows = [f'# {data["number"]:02d}. {data["title"]}', '',
            f'**Keyword folder:** {data["keyword"]}  |  **World:** {data["world"]}  |  **Status:** Complete writing draft; proposed canon; no media produced.', '',
            '`script.txt` contains the selected spoken narration only. This companion contains the development decisions and full directed script. Fiction framing and beat instructions are visual/editorial, never TTS input.', '',
            f'**Narration:** {count:,} words. At 150 words/minute: {clock(spoken)}. Planned pauses/visual holds: {pauses:g} seconds. Estimated total: **{clock(spoken + pauses)}**. Beat ranges below are word-based estimates, not audio alignment or export boundaries.', '',
            '## Premise and promise', '', data['premise'], '', data['audience_promise'], '',
            '## World card', '', '| Field | Definition |', '|---|---|']
    for key, value in data['world_card'].items():
        rows.append(f'| {key.replace("_", " ").title()} | {value.replace("|", "/")} |')
    rows += ['', '## Packaging', '']
    for i, pairing in enumerate(data['packaging'], 1):
        rows += [f'{i}. **{pairing["title"]}** — {pairing["thumbnail"]}', '']
    rows += ['## Two recommended openings — actual hookscore panels', '',
             'Five alternatives were evaluated by the installed `yt-script/hookscore.py`. These are the two highest computed scores; ties preserve authored order. It measures lexical specificity, direct address, stakes words, curiosity words, and brevity using fixed heuristics. It does not measure retention, audience preference, factual truth, emotional strength, or virality. A low direct-address score can suit this channel’s third-person Archivist voice. Author-selected formula below describes narrative intent; the automatic classifier only matches wording. Fictional artifacts are clearly labeled reconstructions, not real receipts proving a factual claim.', '']
    for i, panel in enumerate(scored[:2], 1):
        authored = next(h for h in data['hooks'] if h['text'].strip() == panel['hook'])
        rows += [f'### {i}. {"Selected" if i == 1 else "Alternative"}', '', f'> {panel["hook"]}', '', '```text']
        rows += [f'{k:<12} {v:3d}/100' for k, v in panel['properties'].items()]
        rows += [f'VERDICT      {panel["verdict"]:3d}/100 ({panel["band"]})', f'Classifier   {panel["formula"]}', '```', '',
                 f'**Writing formula:** {authored["formula"]}. {authored["reason"]}', '']
    rows += ['All five alternatives and all measured panels are preserved in `hooks.txt` and `hook-scores.json`.', '', '## Causal outline', '']
    rows += [f'{i}. {step}' for i, step in enumerate(data['causal_outline'], 1)]
    rows += ['', '## Complete directed script', '', 'The Archivist narrates all quoted character speech. No additional actor, cloned voice, music, effects, or footage is authorized by these notes. Planned silence means a pause in narration, not a new audio asset.', '']
    elapsed = 0
    for i, beat in enumerate(beats, 1):
        duration = len(words(beat['narration'])) / 150 * 60 + beat.get('pause_seconds', 0)
        rows += [f'### Beat {i:02d} — {beat["name"]} ({clock(elapsed)}–{clock(elapsed + duration)}; {beat["function"]})', '',
                 f'[ON SCREEN: {beat["on_screen"]}]', '', '**Narration**', '', beat['narration'], '',
                 f'**Sound:** {beat["sound"]}', '', f'**Continuity:** {beat["continuity"]}', '', f'**Production:** {beat["production"]}', '']
        elapsed += duration
    rows += ['## Research and fictional boundaries', '', data['fact_fiction_note'], '']
    for source in data.get('sources', []):
        rows += [f'- [{source["title"]}]({source["url"]}) — {source["supports"]}']
    rows += ['', 'These sources ground only the stated background points. None establishes that the altered rule is possible or that this fictional social outcome is inevitable.', '',
             '## Proposed canon update', '']
    rows += ['- ' + line for line in data['canon_update']]
    rows += ['', '## Production requirements', '']
    rows += ['- ' + line for line in data['production_requirements']]
    rows += ['', 'Shared visual authority: `src/reference-assets/MANNEQUIN_DOC_PROMPT.md` and `MANNEQUIN.md`. Glossy faceless mannequins, textured sets, motivated light, legible typeset artifacts, restrained white/red documentary graphics. Camera and posture carry emotion; no facial animation. Exact shot timing, asset availability, voiceover alignment and rendered appearance remain production tasks for one explicitly selected video under `src/AGENTS.md`.', '',
             '## Editorial and continuity audit', '', f'**Ending:** {data["ending_audit"]}', '', f'**Continuity:** {data["continuity_review"]}', '',
             'Mechanical writing checks: five scored hooks; selected hook matches the opening narration; every beat includes visual, sound, continuity and production directions; narration count excludes notes and alternate hooks; source JSON and spoken file are retained. Artistic and rule review is documented above, not claimed as a measured audience result.', '',
             '## Copy-ready narration', '', 'Copy the complete contents of the adjacent `script.txt` for the chosen narration. Keep this notes file alongside it for visual production.', '', '```text',
             f'Use jobs/{data["keyword"]}/script.txt as the narration draft.',
             f'Use jobs/{data["keyword"]}/SCRIPT_NOTES.md for the beat directions and proposed world rules.',
             'Review the writing before recording. Production requires a separate request selecting this video.', '```', '', 'ship it, or change it?', '']
    (folder / 'SCRIPT_NOTES.md').write_text('\n'.join(rows), encoding='utf-8')
    return {'number': data['number'], 'title': data['title'], 'keyword': data['keyword'], 'world': data['world'], 'words': count, 'seconds_at_150_wpm': round(spoken, 1), 'pause_seconds': pauses, 'estimated_total_seconds': round(spoken + pauses, 1), 'beats':len(beats), 'winning_hook':winning,'hook_score':scored[0]['verdict']}

if __name__ == '__main__':
    paths = [Path(p) for p in sys.argv[1:]] if len(sys.argv) > 1 else list(ROOT.glob('*/episode.json'))
    summary = [build(p) for p in sorted(paths)]
    print(json.dumps(summary, indent=2, ensure_ascii=False))
