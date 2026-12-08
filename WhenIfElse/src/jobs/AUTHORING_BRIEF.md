# Script batch contract

User explicitly requested all 20 scripts, not video production. No rendering, media generation, downloads, publishing, or production workers. Shared `src/` files stay read-only. Read `src/AGENTS.md`, `src/CHANNEL.md`, your exact topic cards, yt-script SKILL.md, hooks.json, and the shared mannequin style document. CHANNEL.md supplies the explicitly requested voice; no previous creator recordings or voice.md exist. Use that authored Archivist voice without blocking this writing request.

Deliver full original spoken English stories: aim 950–1,150 spoken words each, approximately 6–8 minutes at 150 wpm. No padding. Vary plots, character choices, emotional movement, and endings across episodes. Clear artifact first, fiction label visually immediately, explicit rule within ~30 seconds, short turn then begin investigation. 10–14 beats, with hook/turn/body/decision/payoff/close functions. One relevant viewer ask only, at the end. Small cast, 2–3 practical sets, faceless glossy mannequins, restrained posture acting, dark documentary graphics/white type/red accents; brighter daylight when appropriate. No mouth/eye/hair acting. No mandatory music/SFX, new voice generation, or source still reuse. Sound notes may specify narration and intended pauses only; optional effects require later approval.

Files: each assigned keyword folder gets `episode.json` as the editable writing source. Root finalizer will execute the actual hookscore.py on all five hooks and generate `script.txt` (spoken narration only), `SCRIPT_NOTES.md` (complete beat narration plus [ON SCREEN: ...], sound, continuity, production), `hooks.txt`, `hook-scores.json`. Do not create your own formatter or alter other folders. JSON format:

```json
{
  "number": 1,
  "title": "Exact original title",
  "keyword": "Folder Name",
  "world": "MEMORY",
  "premise": "Artifact, protagonist, goal, question and emotional payoff.",
  "audience_promise": "Specific mystery answered.",
  "world_card": {"baseline":"...","altered_rule":"...","scope":"...","timing":"...","mechanics":"...","alternatives":"...","adaptations":"...","tradeoff":"...","status":"Proposed fiction; not approved production canon."},
  "packaging": [{"title":"Exact original title","thumbnail":"..."},{"title":"Different framing","thumbnail":"Different visual promise"}],
  "hooks": [{"text":"Distinct opening approach","formula":"Name from hooks.json","reason":"Why it fits the story"}],
  "causal_outline": ["Discovery -> consequence -> next action"],
  "beats": [{"name":"Object / hook", "function":"hook", "narration":"[HOOK] More narration if useful.", "on_screen":"Immediate primary artifact and label: A fictional case from The Else Archive.", "sound":"Narration only; ...", "continuity":"...", "production":"...", "pause_seconds":0}],
  "sources": [{"title":"Actual verified primary page", "url":"https://...", "supports":"Narrow real-world point; whether spoken or background only."}],
  "fact_fiction_note":"Names, prices, institutions, powers, dialogue and events invented; no real-world statistics asserted. ...",
  "canon_update": ["Specific proposed mechanics and outcome for ledger"],
  "production_requirements": ["..."],
  "ending_audit":"Opening question, planted detail, answer and changed artifact meaning.",
  "continuity_review":"Workarounds respected and exact numbers/clauses checked."
}
```

Exactly five hooks. Root uses the two highest computed scores, retains author formula and classifier separately, replaces `[HOOK]` in beat 1 with winning text. Thus ensure ALL five can open this same story without unsupported claims or spoiling everything. Score is a wording heuristic, not measured retention; never game it with invented performance or extraneous numbers. Fictional quantities are permitted and must match story. Research real-world systems touched with authoritative sources, using web and noting limits. Do not import real statutes, clinical claims or jurisdictional rules into fictional institutions. Distinguish background research from spoken factual claims. All substantial social outcomes are selected speculative branches, not inevitable predictions.

Shared MEMORY canon (#1, #11, #14): voluntary transfer of a bounded lived first-person experience, not a copy. One experiential instance moves to a human recipient or locked shop custody; donor loses ability to relive that event but retains factual knowledge, general skills, photographs, and independently remembered other events. This is an explicit impossible fictional assumption, not neuroscience. No objective recording, mind reading, telepathy, total identity transfer, duplication, or involuntary remote theft. Shop custody cannot create copies; previews are textual descriptions, never experience copies. Recipient knows whose recollection it is. Subjectivity and original errors remain. Transfer back is possible if current holder/custodian consents and the instance is available; a later transfer removes it from the prior holder. Returning never erases new knowledge or events lived since. Shop is Vale Exchange, clerk Iona in charcoal knit. #1 Lena, daughter Tess; rent memory Tess's first word "Mama"; no magical restoration ending. #11 independent protagonist/buyer; itemized childhood episodes, not entire autobiographical identity. #14 new clerk in second person; first-love collateral remains quarantined until an explicit expiry/release condition; meaningful customer agency, no distress-equals-incapacity shortcut.

Shared COPY canon (#2, #18): each adult person can initiate one independent adult physical copy, with same memories at creation; copies are persons and also have the same once-per-lifetime limit (no rapid chains because local licensing requires adult registration and a waiting period; do not use chain-copying in these stories). No obedience, telepathy, experience synchronization or shared body. Existing property and obligations are settled by explicit local fictional institutions, not magically multiplied. Both episodes must state enough to stand alone. #2 and #18 may use different families/characters; same mechanics. Agree any further details between episodes within your assigned group.

All proposed canon stays proposed. Root will build a batch ledger and verify counts, score output, word-based estimates, notes/narration match and cross-episode continuity. Do not claim rendered visual checks or asset readiness.
