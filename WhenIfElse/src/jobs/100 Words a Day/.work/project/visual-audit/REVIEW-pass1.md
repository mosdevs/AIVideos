# Visual review — pass 1

Scope: opened snapshots/contact-sheet-1.jpg, contact-sheet-2.jpg and contact-sheet-3.jpg (all 22 scenes plus final hold), and critical full-resolution snapshots at 315s and 325s. Read current storyboard and affected composition sources. This is sampled visual review, not full-motion playback or an audio verification claim.

P0: none observed in the inspected still samples. All expected source scenes are present, no missing-asset or unintended blank frames are apparent, the opening fictional-case label is present, arithmetic is correct, and the Come / for / tea card is clear and safely placed. S17/S18 preserve the exact plate and crop; sent-state frame preserves it too. Character wardrobe, hand/prop relationships and chair-versus-cushion story distinction remain intact.

## P1 findings before delivery

1. Typeface fallback: all sampled overlays, page text, phone UI and the principal reveal are rendered in a serif family. This differs from the shared documentary sans-serif treatment and the authored Inter declaration. Root has identified an incorrect copied font (Garamond matched by a glob) and is correcting it. Re-snapshot representative short/long callouts, registered page notes and reveal after the replacement because wider Inter glyphs can change clipping/wrapping.

2. S07 key photograph: the inspected phone surface contains a text status (KEY COLLECTED / Boxes can wait) but no actual key photograph. EditScript specifically uses a photograph plus a long written note as free communication. Use a derived viewBox/crop of the actual brass key already visible in supplied image 7 as the thumbnail inside the editable screen. No original modification or generated replacement is needed. Recommended source-pixel crop on 2752x1536 image: x1604, y882, width316, height206 (normalized .58285, .57422, .11483, .13411); the actual key bounds are roughly x1635..1870, y910..1048.

3. S14 practical invitation legibility: current registered text uses categorical placeholders (Route • door number • spare key • kettle), not a complete written note. The supplied script contains no actual address/route/door values, so inventing precise ones would be incorrect. Add a readable documentary transcription of the complete practical intent, using only script-grounded language, while retaining a clear sent-message state and the available read-aloud option. The narration distinguishes logistics already sent in writing from the later emotional live invitation; make that distinction plain.

4. S18 recorder state after speech: at 315s all three spoken words have resolved on the large card, but the phone still reads 00:00 / Ready to record. That state persists until the later sent cue (~323.23s). Preserve the source plate but move the editable interface from waiting to recording at the pressed-record cue, then to a completed/unsent voice-message state after the three words, and to sent at the actual sent cue. The 325s sent waveform is correctly registered and readable.

## Projection-overlap assessment

At 315s and 325s, perspective phone lines are visually distinct with clear baseline separation; no glyphs collide. Their axis-aligned projected bounding rectangles can intersect because the entire phone plane runs diagonally across the frame. This is an expected geometric bounding-box artifact, not a visible text collision. Retain intentional projected overlap annotations for this case rather than moving every line apart on the frame. Recheck actual glyphs after the font correction.

The source pages and phones are registered conservatively to their physical planes. Some page/screen labels are small in full-frame views, which is acceptable as secondary prop content when a parallel title-safe callout carries the consequential text; do not claim small logistical contents are fully readable from a contact sheet. Opening label, counts and principal live-word callouts appear within safe bounds. No callout obscures a face or important hand contact in the reviewed samples. The reveal card overlaps the lower-right portion of the device intentionally, leaving its top UI and contact hand readable.

## Source limitations retained

The house/new-flat backgrounds in supplied 18/19 resemble one another; the composition uses the correct people/table/cushion story content. Mug/teacup proportions vary between supplied plates. These are existing assets, not newly introduced motion or character drift. No unsupported view, parallax, facial animation or motion was added to conceal them.

## Verification limits

Snapshots establish representative visible state and layout only. They do not prove every intermediate frame, actual acoustic sync, export-boundary continuity, encoded audio coverage or full-film semantics. Root should rerun lint/check, out-of-order-seek/boundary checks and media validation after repairs. The final font repair and interface updates are not reviewed in these first-pass images.
