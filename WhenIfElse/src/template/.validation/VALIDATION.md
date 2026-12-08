# Starter verification — December 7, 2026

Status: validated supplied-image starter 1.0.0. No dependency installation or update was performed. It provides fixed-viewpoint still animation and editable overlays; it does not provide character rigs, new camera angles, or procedural 3D acting.

Verified installed dependencies: HyperFrames 0.10.18, Node 26.14.0, Chrome Headless Shell 158.0.8127.88, FFmpeg/ffprobe 9.1-essentials_build-www.gyan.dev, GSAP 3.15.0, Inter 400/700 WOFF2. Browser and source assets resolve locally. Machine: Windows, 8 GB RAM, four logical CPU cores. Bundled workspace Node has no adjacent npm; the already installed Node with npm is used for launcher compatibility.

The documented launcher `C:/Users/Administrator/.codex/skills/hyperframes/scripts/plugin-cli.mjs --script <cached-package>/bin/hyperframes.mjs` ran the verified cached CLI, avoiding npm's slow registry resolution. Cached package: `C:/Users/Administrator/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/hyperframes`. FFmpeg is in `C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin`. These are validation-machine paths, not hardcoded renderer asset paths.

`check --json --samples 5` on the generic starter passed with browser audits active: lint, runtime, layout, contrast zero errors/warnings, 15/15 contrast checks. Retained warning: `film_silent`, because a reusable starter intentionally has no episode audio. Production must add its supplied narration. Actual command output is retained in `check-01.log` and `.hyperframes/artifacts/checks/`.

A 32-second isolated fixture copies the starter, uses one supplied 2752×1536 still, adds a diagnostic 440 Hz tone before second30 and 880 Hz after, and continues the same crop tween for32seconds. It is validation data only and is never part of the starter/episode delivery. All render ranges came from this same master at1920×1080,30fps,delivery,one worker:

| Range | Expected/actual frames | Video duration | Source audio test | Full decode |
|---|---:|---:|---|---|
| [0,30) |900/900|30.000s|440Hz|pass|
| [30,31) |30/30|1.000s|880Hz|pass|
| [29,31) |60/60|2.000s|440Hz at start|pass|

All are opaque H264 MP4,1920×1080,r_frame_rate=avg_frame_rate=30/1, with AAC audio. The range behavior matches the CLI help: seconds are global master time, output begins at0,and matching audio range is carried. Installed implementation uses round(seconds×fps), so pass exact frame-aligned seconds. Adjacent half-open ranges partition the complete master without extra boundary frames.

Decoded frames at master29.9667 and30.0 from separately rendered ranges were compared with the same points in overlapping [29,31). Mean absolute RGB errors were1.14 and1.04/255, consistent with independent lossy encodes. The source framing/crop and overlay state continue; no restart is visible. First/middle/last and late-range decoded frames were opened for inspection; text/mounts were present, local sans-serif font correct, no blank frame or missing still. This samples frames and does not prove every semantic detail of a production episode.

Representative30-second render:13.3MB,4m38.3s wall time; screenshot capture/software GPU; compile1.0s,extract0.1s,audio10.4s,probe0.1s,setup3.2s,capture3m9.0s,encode1m17.9s,assemble5.5s. --no-low-memory-mode on the short range did not enable BeginFrame or improve performance. Keep one active render until a separate measured worker benchmark supports more.

Local Inter font hashes exactly match cached source files:400 SHA2568909904AB6C872EB994093482A88A28ECA2CD95912D7B6FECD72103B0DC07EDC;700 SHA2566F56409FD3D64BB85F7D070BCE20749DB2D66B6D63CEC586CC22D1C761BE2491.

Evidence: `validation-results.json`, `boundary-frame-comparison.json`,render logs,MP4s,decoded PNGs,and `contact-sheet.jpg`. No test-tone audio or calibration graphics should be copied into episode outputs. No preview server or render worker remains running for this starter validation.
