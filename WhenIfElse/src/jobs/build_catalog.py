"""Finalize the 20 writing drafts, verify deliverables and build the reading index."""
from pathlib import Path
import hashlib
import json
import re
import sys
from urllib.parse import quote
sys.dont_write_bytecode = True
from finalize_scripts import ROOT, build, words, clock

workspace = ROOT.parent
topic_text = (workspace / 'WhenIfElse_20_Topics_and_Titles.md').read_text(encoding='utf-8-sig')
expected = {int(n): title for n, title in re.findall(r'^\|\s*(\d+)\s*\|\s*\*\*(.*?)\*\*\s*\|', topic_text, flags=re.M)}
assert len(expected) == 20
paths = sorted(ROOT.glob('*/episode.json'), key=lambda p: json.loads(p.read_text(encoding='utf-8-sig'))['number'])
assert len(paths) == 20
summary = []
ledger = ['# Proposed canon ledger — twenty writing drafts', '',
          'These choices support this script batch. They are proposed writing canon, not approved production, existing audience evidence or an instruction to render a queue. Worlds remain separate; MEMORY appears in 1/11/14 and COPY in 2/18. Every script explains its own rule.', '',
          'Source authority: `src/CHANNEL.md`, `src/AGENTS.md`, the supplied topic cards, and the shared mannequin visual guide. The explicit batch-writing request authorizes these twenty writing drafts. Later production follows the one-selected-video workflow.', '']
validations = []
for path in paths:
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    assert data['title'] == expected[data['number']], (path, 'title differs from supplied title')
    assert len(data['packaging']) >= 2
    assert len(data['causal_outline']) >= 3
    assert len(data['sources']) >= 1
    assert all(key in data['world_card'] for key in ['baseline','altered_rule','scope','timing','mechanics','alternatives','adaptations','tradeoff','status'])
    result = build(path)
    script = (path.parent / 'script.txt').read_text(encoding='utf-8')
    notes = (path.parent / 'SCRIPT_NOTES.md').read_text(encoding='utf-8')
    scores = json.loads((path.parent / 'hook-scores.json').read_text(encoding='utf-8'))
    assert script.startswith(scores[0]['hook'])
    assert len(scores) == 5
    assert scores[0]['verdict'] >= scores[1]['verdict']
    assert len(words(script)) == result['words']
    assert 900 <= result['words'] <= 1350, (path,result['words'])
    assert notes.count('[ON SCREEN:') == len(data['beats'])
    assert notes.rstrip().endswith('ship it, or change it?')
    assert '[HOOK]' not in script and '[ON SCREEN:' not in script
    assert 'TODO' not in script and 'lorem ipsum' not in script.lower()
    assert 'fictional case from The Else Archive' in data['beats'][0]['on_screen']
    assert all(0 <= b.get('pause_seconds',0) <= 10 for b in data['beats'])
    expected_script = '\n\n'.join(b['narration'].replace('[HOOK]', scores[0]['hook']).strip() for b in data['beats']) + '\n'
    assert script == expected_script
    result['script_sha256'] = hashlib.sha256(script.encode('utf-8')).hexdigest()
    summary.append(result)
    validations.append({'episode':data['number'],'checks':'pass','title_matches_supplied':True,'five_hooks_scored_by_installed_tool':True,'narration_matches_selected_directed_script':True,'all_beats_directed':True,'runtime_recalculated':True,'script_sha256':result['script_sha256']})
    ledger += [f'## {data["number"]:02d}. {data["world"]} — {data["title"]}', '',
               '**Rule:** ' + data['world_card']['altered_rule'], '',
               '**Mechanics:** ' + data['world_card']['mechanics'], '',
               '**Alternatives:** ' + data['world_card']['alternatives'], '']
    ledger += ['- ' + line for line in data['canon_update']]
    ledger += ['', '**Ending audit:** ' + data['ending_audit'], '']
assert [r['number'] for r in summary] == list(range(1,21))
(ROOT / 'CANON_LEDGER.md').write_text('\n'.join(ledger), encoding='utf-8')
(ROOT / 'script-manifest.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
report = {'date':'2026-12-07','status':'20 complete writing drafts','episodes':20,'hook_candidates_scored':100,'total_narration_words':sum(r['words'] for r in summary),'method':'Installed yt-script/hookscore.py run on five written alternatives per episode; score is a wording heuristic, not audience data. Spoken words counted as lexical tokens with apostrophes/hyphens inside words. Runtime = words/150 plus explicitly planned holds.','validation':validations,'editorial_review':'All 20 episodes received a separate reviewer pass for rule consistency, title/selected-hook accuracy, opening/payoff, alternatives, chronology and one closing ask. Found and corrected alibi hook overstatement, three memory alternate-hook inaccuracies, one absolute memory-return wording, daughter-card chronology and ring repair terminology. WORDS dialogue budget independently checked as12+8+31+26+20+3=100.','limits':['Drafts and proposed canon need creator editorial review.','No audience analytics or retention results were measured.','No fresh yt-viral competitor ranking was run; the earlier supplied title-pack benchmark was not independently reverified or represented as new research.','Public authoritative background pages were read directly by HTTP after the web search tool rejected requests. Sources and precise limits are in each notes file.','No voiceover, assets, rendered media, exact audio alignment or media-production readiness was verified.']}
(ROOT / 'VALIDATION.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
rows=['# WhenIfElse — 20 complete script drafts', '',
      'Each keyword folder contains a finished spoken narration draft in `script.txt`, plus its full development and production handoff in `SCRIPT_NOTES.md`. The original twenty titles are preserved inside the notes. Folder names use the primary topic keyword or phrase, including qualifiers that distinguish related episodes.', '',
      '**Voice:** The Archivist defined in your supplied CHANNEL.md: calm, curious, warm and precise. No previous personal voice profile was available; this explicitly supplied channel voice was used. **Format:** Standalone fictional documentaries with one altered rule, one primary artifact and a complete human story. **Status:** Writing drafts and proposed canon; review before recording.', '',
      f'**Completed:** 20 scripts, {sum(r["words"] for r in summary):,} narration words, 100 hook candidates scored. Estimated totals include the small planned pauses, calculated at 150 words per minute. Actual recording duration will vary.', '',
      '| # | Original title | Keyword folder / narration | Full script notes | Words | Estimated runtime |',
      '|---:|---|---|---|---:|---:|']
for r in summary:
    folder = quote(r['keyword'])
    rows.append(f'| {r["number"]} | {r["title"]} | [{r["keyword"]}/script.txt]({folder}/script.txt) | [Notes]({folder}/SCRIPT_NOTES.md) | {r["words"]:,} | {clock(r["estimated_total_seconds"])} |')
rows += ['', 'Every folder includes:', '',
         '- `script.txt` — selected narration only, ready to copy into the voiceover workflow; no production directions or alternative hooks to read aloud.',
         '- `SCRIPT_NOTES.md` — premise, complete world card, two title/thumbnail pairings, two best hooks with actual score panels, causal outline, full narration for each beat with [ON SCREEN: ...], sound/continuity/production notes, word count/runtime, linked research, proposed canon and ending audit.',
         '- `hooks.txt` and `hook-scores.json` — all five candidate hooks and the installed skill scorer’s results. Scores describe wording only; the notes distinguish intended formula from the automatic classifier.',
         '- `episode.json` — editable structured writing source for regenerating the handoff.', '',
         'Batch records: [proposed canon ledger](CANON_LEDGER.md), [script manifest](script-manifest.json), [validation report](VALIDATION.json). Shared channel and production instructions were treated as read-only.', '',
         'The earlier yt-viral benchmark in the supplied topic pack was background context, not a new outlier study. This batch applies concrete hooks, fair discoveries and artifact payoffs without predicting views. Authoritative background pages were checked directly over public HTTP because web search returned a request error; each episode states what those sources support and what remains invented.', '',
         'A separate reviewer pass checked every story. Revisions corrected hook overclaims, a chronology ambiguity and prop terminology. The speech-budget story uses exactly 100 in-world spoken words: 12 + 8 + 31 + 26 + 20 + 3. Narrator words do not consume the character’s allowance.', '',
         'The batch-writing request is complete. Each later video-production request must select one folder, then follow src/AGENTS.md with the final narration, supplied voiceover and assets.', '',
         '```text', 'Open the desired keyword folder.', 'Copy script.txt for the spoken narration.', 'Read SCRIPT_NOTES.md for the hooks, story rules and visual directions.', '```', '', 'ship it, or change it?', '']
(ROOT / 'README.md').write_text('\n'.join(rows),encoding='utf-8')
print(json.dumps({'scripts':len(summary),'words':sum(r['words'] for r in summary),'min_words':min(r['words'] for r in summary),'max_words':max(r['words'] for r in summary),'runtime_range':[clock(min(r['estimated_total_seconds'] for r in summary)),clock(max(r['estimated_total_seconds'] for r in summary))],'hook_candidates':100,'status':'all content checks passed'},indent=2))
