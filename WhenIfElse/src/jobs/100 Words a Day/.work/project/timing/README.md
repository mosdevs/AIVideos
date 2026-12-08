# Local narration timing verification

Only `100 Words a Day` was analyzed. Voice.wav and the final script were preserved.

- Voice.wav: SHA-256 `3d54be71bd9b633063d6cc9f1d6d66d7a8bc4c8248da39411474f70ddd2e107c`; mono PCM16, 48 kHz, 19,792,346 samples, **412.3405416667 seconds**.
- Every sample in every normalized scene WAV matches its assigned range in Voice.wav. Every interscene gap contains exactly 14,400 zero samples (0.3 s). All CSV boundaries match calculated sample positions within 0.000001 s. See `pcm-verification.json`.
- Concatenating S01.txt–S22.txt matches final script.txt exactly after whitespace normalization; both have 1,015 whitespace words. See `script-verification.json`.
- Delivery plan at 30 fps: **12,371 frames**, 14 clips; 13 clips of 900 frames and a final 671-frame clip (22.3666667 s). This preserves all narration with under one frame of visual hold.

## Local acoustic alignment

Installed Windows `System.Speech` / Microsoft Speech Recognizer 8.0 en-US performed constrained acoustic alignment of the supplied scene text against local analysis-only 16 kHz WAV derivatives. No software, models, or dependencies were installed/downloaded. FFmpeg already existed at `C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin/ffmpeg.exe`.

`word-alignment.json` contains 18 complete scene alignments, including all six spoken exchanges, all ledger updates, recorder opening, the three-word reveal, and message sending. `cue-timings.json` extracts the required editorial cues and records a forward-rounded 30 fps frame for each. The workshop quotation is exactly 31 whitespace words, consistent with the source ledger arithmetic.

Full constrained grammar recognition did not reliably align S14/S15/S16/S22. Partial sentence and dictation attempts are retained as diagnostics and **must not be treated as reliable complete word alignment**. Their scene ranges remain sample-exact. S14's complete sent invitation and S16's already-sent key question/answer are static from their scene starts as EditScript explicitly directs, so no guessed intra-sentence animation is needed. Do not use `*-dictation.json`, `*-sentences.json`, or `*-phrase-groups.json` to drive rendering.

The Windows engine's internal word offset fields showed a 3× scaling defect for 48 kHz input. Analysis was rerun with 16 kHz derivatives; phrase duration and final word end then agreed to within the recognizer's 10 ms resolution. Word positions are phrase-relative and `word-alignment.json` adds the recognized phrase onset plus the verified master scene offset. Private field extraction is pinned to the assembly version recorded in that file.

Constrained recognition verifies acoustic timing against a known script, and does not constitute an independent transcript. Existing independent audio-only content checks in VoiceSegments were inspected: matching ratios 0.99726 (S01–S12) and 1.0 (S13–S22), with the only reported difference being the spelling `altogether` / `all together`. No new source audio was transmitted externally.

Model timings carry acoustic boundary uncertainty; they are not manually heard measurements. Scene sample ranges are exact. Critical edit cues use the local model estimates and forward frame rounding.
