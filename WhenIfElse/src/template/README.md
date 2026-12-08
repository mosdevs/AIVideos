# Supplied-image HyperFrames starter 1.0.0

Reusable implementation for approved supplied stills. This is a fixed-viewpoint image workflow, not a mannequin rig. The neutral SVG is an original calibration plate and must be replaced in a production copy.

Copy `index.html`, `compositions/`, `assets/`, and `hyperframes.json` into the selected job's `.work/project/`; do not copy `.validation/`. Keep the shared starter read-only during ordinary production. Author one root master and one sub-composition per editorial scene. Hosts, roots, and timeline keys must match. All scene/audio times use the complete master, and render boundaries are unrelated to scene cuts.

The crop tween acts on `plate-camera`; document/phone planes inside it follow the still. Set scene-specific translation, scale, and projected screen coordinates in the production copy. Preserve the source image perspective; crop/pan/zoom cannot supply unseen views or character animation. For a still hold, omit the tween and mark deliberate `data-hold`.

The document plane is editable DOM text. Replace its content and geometry with approved story text. Use a CSS matrix3d or SVG homography to map to a measured physical plane where required. Keep UI local to the original physical screen. Screen text should not imply a different camera angle. Never regenerate exact text inside the image.

Bundled locally: GSAP 3.15.0 and Inter 400/700, copied from verified installed HyperFrames 0.10.18. No render-time CDN is needed. Scene CSS defines font faces to local files. No timers, wall clock, random values, media seeking, or autonomous playback are used. Scene timelines are paused and derive visible state from HyperFrames seeks.

Append narration as one root `<audio>` with a stable id, source `assets/...`, `data-start="0"`, actual duration, gain 1, and its own track. Copy the original narration byte-for-byte; do not stretch or normalize it. Add only approved SFX as separate stable audio elements. No automatic music, voice generation, or additional dialogue.

Validate the full composition using HyperFrames `check --json` and snapshots of every scene/cut/export boundary. Render using the verified CLI `render --start <seconds> --end <seconds> --fps 30 --quality delivery`. Ranges are half-open frame ranges and retain global seek state and corresponding audio; confirm this on the installed machine using the validation evidence. Validate temporary MP4s with ffprobe/decode, then promote only successful outputs without overwriting existing validated files. Keep all job-specific scripts, logs, manifests, and edits in the selected job.

Shared appearance authority: `../reference-assets/MANNEQUIN.md`; channel and production control: `../CHANNEL.md` and `../AGENTS.md`. Deep blacks, white type, restrained red accents, textured supplied plates, readable documents, modest camera motion, and concise fictional framing are the defaults. Reference stills are look-only and are never deliverable footage.

See `.validation/VALIDATION.md` for actual tests and current tool paths. Missing tooling is a blocker; this starter never installs or updates dependencies.
