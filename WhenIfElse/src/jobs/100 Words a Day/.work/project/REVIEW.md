# Visual review — final preview pass

## Scope and evidence

Reviewed all four `snapshots-final/contact-sheet-*.jpg` sheets, covering 29 contact frames for all 22 story scenes and the ending hold; additionally opened full-size frames at 115s, 240s, 313.5s, 314.2s, 316.95s and 323.3s. Read the frozen storyboard, current S01/S03/S14/S18/S20 compositions, final check JSON and lint/preview logs. All claims below are limited to these project preview samples and recorded check output. No numbered delivery clip has been visually inspected here.

## Findings

**P0: none observed.** The fictional-case label reads clearly at the opening. All 22 planned scenes and the final hold appear. Nina's slate-blue shirt/tan trousers and her father's charcoal cardigan remain consistent. Overhead and hand-held plates preserve their given viewpoints; camera treatment is limited to restrained image reframing. The exact tally resolves to 100. The `Come / for / tea` reveal is clean and legible. S17/S18 preserve one static image plate while only editable screen state and the numbered-word card change. The at-115s frame now includes a photographic brass-key thumbnail cropped from supplied image 7; it registers inside the phone alongside the key already physically on Nina's knee, consistent with the phone showing that same key's photo. S14's phone now shows script-grounded practical intent without inventing address or route values.

The word-card timing is correct in the latest snapshots. The observed acoustic cue record gives COME 313.3605s, FOR 313.7705s and TEA 314.0005s. At 313.5s only COME is shown; by 314.2s all three are shown. The recorder changes from waiting to recording at the press cue, and to sent at the later send cue. No cue-timing repair is indicated by these frames.

## Remaining P1 readability item

S20's written cushion question is composed on the small paper slip and perspective-registered correctly, but that is the only rendering of the question. The check estimates its two text lines at about 5.5px in the full frame, below the 28px reading floor; the contact samples likewise show it as fine print. Add a title-safe transcription or modest nearby callout with the exact question `Where shall I put the cushion?` while keeping it distinct from dialogue; it is written text. The existing crop and chair/cushion staging are appropriate.

S14's practical phone message and most phone/page microcopy remain small in the full shot. S14 now carries all information specified by the narration in editable registered phone UI and avoids fabricated values. If requiring comfortable phone-size readability, add a parallel title-safe readable transcription of the same script-grounded note. The existing `TEXT INVITATION SENT` label identifies the state but does not reproduce the note itself. This is a second, lower-priority polish item; keep supplied script/narration unchanged.

## Automated warning disposition

The saved check report records **0 lint errors/warnings, 0 runtime errors/warnings, 0 layout errors/warnings, 0 motion errors/warnings, 0 contrast errors/warnings, and 0 audio errors/warnings**. Its craft pass records **18 warnings**, all `text_below_floor`; the layout pass records **6 informational `text_occluded` items**. The reports were generated from changed inputs and current project state, but visual inspection here is of the current `snapshots-final` previews.

- The small registered phone UI, route sign, tool-plan note, ledger writing, and eyebrow text are secondary artifact texture. Larger scene cards/callouts carry key facts such as 97/100, route question, 51 used, 77 used, 97 used/3 remaining, the sent writing state, the waiting/recording state, 100/100, and the six-exchange total. These warnings are understood as intentionally small source-plane text, not a substitute for a readable title-safe treatment where a question/record must be read. S20's question remains the P1 exception above; S14 could use optional duplication.
- The six occlusion notices arise where a perspective-registered SVG plane overlaps the still-image element in the checker’s axis-aligned sampling. The samples visibly show the editable ledger/notes on top of their still plates, so this overlap is intentional. No observed glyph collision or clipping was found in those regions. The warning is treated as an image-plane false positive, not a hidden text defect.
- No check reports a scene/runtime/audio error. This review does not establish encoded clip audio offsets or exported media validity.

## Source limitations and verification limits

The supplied S20/S21 rooms remain visually similar in their backgrounds, and cup/mug proportions vary across source stills. The existing staging preserves the critical canon distinction: the original cushioned armchair stays at the house; the father carries only its cushion and sits on another chair. These are limitations of the supplied plates, not newly introduced discontinuities. No alternate viewpoint, generated media, false parallax, added voice or unsupported movement was used to hide them.

Preview frames establish only representative states, including requested reveal moments. They do not prove every frame between samples, exact synchronization beyond the saved cue data, clip-boundary continuity after encoding, complete audio coverage in the eventual MP4s, or decoded output validity. Those remain for the delivery renderer/clip validator to establish. `src/template/VISUAL-DECISIONS.md` already exists and was left unchanged.
