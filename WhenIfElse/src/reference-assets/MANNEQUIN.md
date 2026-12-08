# Mannequin Documentary — Shared Visual Style Guide

## 1. What this file controls

Use this document as the reusable **visual style** for WhenIfElse / The Else Archive videos. It describes how approved scenes should look and move. It does not write the episode, replace supplied narration, select a job folder, schedule production, or export files independently.

Production is controlled by `../AGENTS.md` when this file is placed in `reference-assets/`. That file defines the one-video-per-request workflow, timing, HyperFrames integration, validation, and stopping. `../CHANNEL.md` defines channel identity, tone, fictional framing, and canon. The selected job's final script and voiceover define content and timing. If this guide is viewed as a standalone Downloads copy, resolve these paths only after placing it in the channel workspace.

This guide replaces the older visual working defaults in `CHANNEL.md` where they differ, including its warm-paper/cool-blue palette. It does not override the channel's fictional-documentary concept or require every episode to feel threatening. Preserve curiosity, empathy, wonder, and emotional range alongside suspense. Follow the user's latest explicit changes and higher-priority instructions.

The user supplies the final script, voiceover, and episode assets. Do not rewrite the script, change tense, add dialogue, impose cold opens/cliffhangers, generate a new narrator, or force a true-crime structure to match the reference film. Documentary techniques are applied to the supplied story. Keep the opening fictional framing required by the channel, such as “A fictional case from The Else Archive,” in the visual treatment without altering narration.

This is a shared Markdown reference, not an installed `SKILL.md`. Codex loads it because `AGENTS.md` explicitly points here; the user should not need to paste it into each scene prompt.

## 2. Reference provenance and use

The supplied `refs/` folder contains **61 extracted source-film stills**, each 1920 x 818. The original brief identifies the source as fern, *The Kids Who Hacked The CIA*: <https://youtu.be/PmtFtWVrxFE>. Its scope framing and 25 fps describe that reference, not our output settings. The original document's measurements and estimates are reference observations, not independently verified metrics or mandatory targets for new videos.

Use the stills to understand materials, lighting, camera placement, depth, pose, and graphic treatments. During initial template setup, inspect the complete set and record the reusable decisions. During production, inspect the relevant stills for the planned shots and compare renders against those decisions. Never claim inspection or measured similarity without actually performing it.

These images are **look references**, not deliverable footage or an asset kit. They do not contain a reusable 3D mannequin, clothing rig, room geometry, unseen viewpoints, material maps, or permission to redistribute the film's imagery. Do not insert source stills into output by default, recreate its exact story, or copy its branding, logos, voice, script, distinctive shot sequence, or sound identity.

Production still needs the assets used on screen. A scene may use a reusable 3D model/rig, code-built props, textured set, local fonts, and code-drawn graphics instead of a newly generated illustration. Other scenes may need topic-specific photographs, contracts, documents, maps, or illustrations. Reuse the approved shared kit to reduce repeated asset preparation; assess missing assets per storyboard rather than requiring a new image for every shot or assuming none are needed.

## 3. Core visual identity

1. **Glossy faceless mannequins.** Principal people have white-grey lacquered plastic skin, a smooth elongated egg-shaped head, faint nose/brow/chin structure, and no visible eyes, mouth, or hair. Use realistic adult proportions and natural hands. Clothes carry texture, folds, and identity.
2. **Grounded textured environments.** Hero sets and props use convincing materials, scale, contact shadows, reflections, and visible wear where appropriate. Avoid flat clay rooms, floating furniture, or untextured placeholder props. Deliberately abstract graphic sequences are exceptions, not substitutes for unfinished sets.
3. **Restrained acting, expressive camera.** A legible pose anchors the action. Small breathing, hand, or weight movements are sufficient. Camera position, movement, focus, lighting, and cutaways carry much of the emotional information. Do not add facial acting to faceless heads.
4. **Motivated cinematic light.** Prefer controlled low-key interiors with readable subjects, practical lamps, monitors, windows, and shaped reflections. Darkness must not hide essential story information. Warm daylight and brighter settings are valid when the episode calls for them.
5. **Depth and material contrast.** Glossy skin contrasts with rough fabric and detailed environments. Foreground occlusion, layered staging, shallow-focus inserts, and wider spatial views create depth.
6. **Documentary mixed media.** Combine mannequin scenes with legible documents, maps, timelines, diagrams, and labels when they explain the narration. No fixed runtime ratio or compulsory number of inserts applies to every video.
7. **Controlled graphics.** Dark backgrounds, restrained red grids/accents, crisp white type, and brief seeded text-scramble entrances form the shared overlay language. Keep important artifacts and text readable.
8. **Story-led selection.** Hacker bedrooms, tactical teams, prisons, red tunnels, and specific costumes in the references are subject examples. Use only environments, props, and actions justified by the supplied episode.

The original index uses register names. Keep these as an optional visual vocabulary, choosing the mix for each episode rather than copying the source film's runtime proportions:

| Register | Treatment and appropriate role |
|---|---|
| A | Textured mannequin scenes: people, places, and consequential action |
| B | Wireframe build-in: a location or structure resolves into textured register A |
| C | Red-grid stylized void: a deliberately abstract state, mechanism, or emotional beat |
| D | Black-void spotlight stage: isolated objects/figures for a clear explanatory beat |
| E | Red-grid motion graphics: relationships, flows, chapter labels, or timelines |
| F | Documents and headlines: readable approved artifacts with selective highlighting |
| G | Supplied/licensed footage or original 3D stand-ins: context when the job calls for it |
| H | Quote/audio cards: supplied or approved recordings and quotations only |
| I | Maps: geographic context consistent with the approved story and assets |

## 4. Format and pacing

The default delivery settings come from `AGENTS.md`: **1920 x 1080, 30 fps, numbered 30-second MP4 ranges** from a single continuous HyperFrames timeline. Recompose the scope references for 16:9: preserve their lens/depth/negative-space principles while arranging subjects and graphics for the full delivery frame. Do not automatically crop, stretch, or add letterbox bars to imitate the reference aspect ratio.

Thirty seconds is a file boundary, not a continuous shot requirement. Use multiple shorter shots where helpful, often a few seconds each, or longer holds when narration and action justify them. An establishing view, interaction, reaction pose, and meaningful detail can form a sequence; do not impose the same coverage formula on every scene. An exact seven-minute voiceover yields 14 full clips; preserve the actual supplied duration otherwise.

Carry ongoing motion, focus, graphic state, and audio across file boundaries. Avoid repeated openings, artificial endings, automatic fades, or inserted black pauses every 30 seconds. The user's manual assembly should recover one continuous story.

## 5. Mannequins, clothing, and continuity

### Geometry and materials

Use a consistent approved mannequin model/rig. Smooth the head/body silhouette; avoid visible toy hinge seams, exaggerated cartoon anatomy, realistic skin pores, painted facial features, or accidental eye sockets. Hands must remain plausible in close-up and contact objects convincingly.

For a Three.js physical-material starting point, the reference brief suggests off-white `#E2E4E8`, low metallic response, roughness near 0.22, strong clearcoat, and clearcoat roughness near 0.06. These are **tuning starting points**, not required API values or evidence of a matched render. Adjust using the actual pinned renderer, lighting, color management, and snapshots. Preserve form in highlights instead of blowing the head into a featureless white patch.

Use physically credible cotton, denim, fleece, wool, and other story-appropriate fabrics. Visible weave, seams, garment thickness, and folds matter. Rough fabric should contrast with polished skin; a roughness range near 0.85–0.95 may be a starting point, with appropriate detail and optional supported sheen. Fabric folds need geometry or convincing normal detail, not painted shadows alone.

### Identity and acting

Assign stable character IDs, silhouette/proportions, outfit IDs, materials, and prop associations in the shared kit and job continuity record. Adapt costumes to the episode instead of assigning every protagonist a red shirt or hoodie. Allow changes only when planned by the script. Do not turn the reference's faceted “betrayer” model into an automatic visual code for moral guilt.

Examples of readable poses include seated work, a phone to the ear, a hand resting on a document, a slumped seated posture, arms crossed, a paused walk, or hands on the head. Use only relevant poses supported by the rig. Micro-motion should reinforce the pose without dancing, constant gesturing, or lip sync. Avoid moving fingers through keyboards, phones, clothing, or faces.

The source also includes distant officers with covered faces and realistic animals. They are optional scene-specific treatments, not mandatory cast members or an exception that requires photoreal human faces. Add them only when the episode and available approved assets support them.

## 6. Sets, textures, props, and asset reuse

Build enough genuine spatial detail for the planned views, reflections, and camera paths. Dress locations with story-relevant furniture, fixtures, cables, paper, equipment, and wear. Avoid filling every scene with generic hacker clutter or irrelevant props. A room need not be modeled beyond what the planned camera and reflections require.

Reference location vocabulary includes monitor-lit bedrooms, glass institutional lobbies, textured terraced streets, warm apartments, cool offices, corridors, and isolated dark rooms. Adapt that material and lighting language to the story's archive, shop, home, school, workplace, or other approved setting. Abstract grid voids, spotlight stages, and monochrome spaces are deliberate visual registers for explanation or emotion; do not use them to conceal missing essential assets.

Use suitable local albedo/base-color, normal, roughness, and ambient-occlusion maps when needed. Choose resolution for screen coverage: a macro hero prop may need more detail than distant dressing. Avoid mandating 4K maps on everything, stretching textures, obvious tiling, or unnecessary geometry that makes the VPS unusable. Check UVs, scale, shadows, reflections, contact, and aliasing in rendered frames.

Reuse approved models, clothing, sets, props, material libraries, HDRIs, fonts, and camera functions from `template/`. Episode-specific copies/variants live in the selected job. The stills are not a substitute for those resources. Free asset repositories may help during authorized setup, but verify each chosen file's license and attribution; do not assume every item on a site is free or suitable for redistribution. Record actual sources in `CREDITS.md` and bundle approved assets locally.

## 7. Camera and focus language

Choose camera movement to reveal information, scale, relationships, or emotional distance. Keep most motion deliberate and modest; occasional faster transitions or frozen-tableau orbits need a story reason. A fully still shot is allowed when it serves clarity or pacing. Do not add constant shake solely to satisfy a style rule.

| Reusable move | Visual purpose |
|---|---|
| `CREEP_PUSH` | Slow discovery or growing attention to an object/person |
| `SLIDE` / `MACRO_SLIDE` | Reveal detail through parallax or move across an artifact |
| `PULL` | Reveal context, isolation, or a consequence outside the opening view |
| `CRANE_TOPDOWN` | Reveal spatial order or a figure's relationship to a place |
| `ORBIT_FROZEN` | Inspect a meaningful held moment without exaggerated acting |
| `FLY_THROUGH` | Link locations or move from exterior context to interior action |
| `WIREFRAME_BUILD` | Introduce spatial structure before textured resolution |
| `MAP_DIVE` | Move from geographic context to a location supported by approved imagery/data |
| `OTS_SCREEN` | Connect a character's attention to a legible screen or document |
| `LOW_HERO` / `SYMMETRIC_WIDE` | Establish scale, authority, symmetry, or distance as the story requires |
| `FISHEYE_POV` / `SPLIT_CUTAWAY` | A motivated device view or spatial comparison |
| `HANDHELD_FLOAT` | Optional subtle seeded variation when observation should feel less formal |

These names are component design vocabulary, not claims that functions already exist. Implement only the moves needed in the approved template. Lens equivalents around 18–24 mm for spatial wides, 35–50 mm for natural views, and 85–135 mm for details/portraits are useful starting points; choose actual camera settings for the frame and set scale.

Use foreground glass, railings, plants, door frames, or props to create depth when they do not obscure essential action. Inserts can isolate a hand, document clause, phone, mouse, key, receipt, or other consequential detail. Focus should guide attention; essential text and decisive action must remain legible. Wides need not have macro-level blur.

Prefer purposeful cuts. Wireframe-to-textured reveals, screen pushes, spatial fly-throughs, and restrained glitch treatments are optional transitions. No forced glitch, orbit, macro quota, chapter blackout, or dramatic camera roll applies to every scene. Keep complex moves collision-free and coherent with geography and continuity.

## 8. Lighting, grade, and rendering cost

Place motivated lights first: window/daylight, practical lamp, monitor, ceiling fixtures, street lighting. Shape the key, fill, rim, and reflection environment so glossy forms read against the background. Use warm/cool separation where motivated, contact shadows under people/objects, and plausible bounced light. Examples include cool monitor light with a warm practical, warm blinds daylight, and a dim corridor with localized pools of light.

Keep blacks deep without destroying information, highlights controlled without losing the plastic silhouette, and saturation selective. Red is an accent or a deliberately chosen abstract register, not a universal overlay. Warm daylight is a valid reference exception and a useful source of emotional range. Bloom, vignette, grain, haze, and motion blur should remain restrained and deterministic; never hide modeling defects behind them.

The original reference analysis reports approximate/claimed measurements including median brightness 0.21 and corner brightness around 68% of the center. Treat them as observations of sampled source frames, not pass/fail luminance targets for the new 16:9 videos. Do not label new footage “measured” or “matched” without an actual measurement procedure and result.

Use the pinned renderer's supported color management, physically based shading, shadows, reflections, antialiasing, and depth-of-field methods. Apply footage treatments through the installed HyperFrames/media workflow where appropriate. Benchmark the heaviest shot on the actual computer/VPS. Do not require path tracing, 128–512 samples, or 8–16 temporal subframes on every frame; those original suggestions may be impractical on a CPU VPS. Prefer the approved realtime/raster setup when it meets the look. Any optional pre-rendered asset must remain compatible with the master HyperFrames timeline and validation contract.

## 9. Documentary graphics and artifact readability

### Labels and type

Use a consistent bold white sans-serif with a restrained red glow/accent for selected names, dates, locations, and chapter labels. Place lower-left labels on a subtle crosshair/grid treatment when appropriate; adapt placement to the 16:9 frame and actual subject. Bundle the chosen font locally and preserve action/title safe margins. Do not obscure hands, faces, decisive props, or required fictional framing.

A short seeded glyph-scramble entrance may resolve into stable text. Display the finished text long enough to read; do not scramble every subtitle or leave nonsense glyphs in important labels. Use one shared timing/typography system rather than new fonts and effects for each shot.

### Documents and headlines

Use actual supplied records for factual material. For this channel, **fictional receipts, contracts, case files, maps, and notices are permitted when the approved script calls for them and the episode is clearly framed as fiction**. Keep names, amounts, dates, and world rules consistent with that script. Do not present fictional artifacts as genuine real-world evidence or invent quotes/statistics/citations attributed to real sources.

Typeset consequential text accurately as editable graphics; do not rely on image-generated small print. Use restrained yellow highlighting, red annotation, careful crop/zoom, and enough hold time to direct the eye to the relevant clause. Do not fabricate a real publisher's headline, official seal, or source number for decoration. Citation marks such as `[n]` are used only when they correspond to the actual source list; a fictional archive ID must remain distinguishable from a research citation.

### Grid, diagrams, maps, and quote cards

Use dark/black space, fine red grids, white nodes/icons/connectors, and limited red emphasis for relationships, timelines, or mechanisms. Animate one explanatory change at a time and synchronize it with narration. Avoid meaningless code rain, random numbers, or busy HUD decoration.

Maps use approved local imagery or baked geographic data for real places. Fictional maps must agree with the episode's world. Quote/audio cards are appropriate only for supplied or approved quotations/recordings; they do not authorize new dialogue, impersonation, TTS, or cloned voices. Do not add an “AI-generated voice” label merely because it appears in a reference; use accurate disclosures for the actual media and job requirements.

## 10. HyperFrames and supporting skills

Author the complete video as one HyperFrames root composition with scene sub-compositions. Default delivery is local numbered 30-second exports under `AGENTS.md`; there is no separate full-film exporter in this guide. Follow actual installed HyperFrames documentation for commands and runtime contracts.

For Three.js/canvas content, derive visible state from the documented `hf-seek` timeline time. Resolve scene-local offsets explicitly; frames may be sought out of order or directly at a later export range. Register heavy setup in the documented `window.__hf.buildReady` mechanism, and register asynchronous frame work synchronously through the seek event's documented `waitUntil` API. Do not use a free-running animation loop, wall-clock time, accumulated deltas, unseeded randomness, or playback history as the rendering clock.

Use compatible installed Three.js, cinematic, and web-testing skills to build/review/test this look. The exact identities and capabilities of the planned “Watch” and “rea-video” skills must be verified from their installed documentation. They do not replace HyperFrames, start a different video, install themselves, or create ongoing watchers by being named here. The production controller and stop conditions remain in `AGENTS.md`.

Preserve supplied voiceover timing and words. Use approved music, ambience, and effects only when the job authorizes them, always subordinate to intelligibility. Do not force the source film's narrator, speech rate, dialogue, sting, chapter structure, or sound library onto the episode.

## 11. Visual acceptance checks

Review actual rendered images, including representative wide, medium, macro, dark, bright, graphic, transition, and clip-boundary frames as applicable. Check:

- Consistent glossy faceless mannequin geometry, clothing texture, outfit identity, plausible hands, and supported poses.
- Grounded sets/materials, contact, lighting, reflection detail, and no visible placeholders.
- Clear story-relevant staging, purposeful camera movement, coherent geography, controlled focus, and readable decisive details.
- Consistent typography/grid/label language with accurate text, actual sources where needed, and the correct fictional framing.
- Correct composition at the approved job dimensions and frame rate (default 16:9, 1080p/30 fps), rather than accidental adoption of the scope/25 fps reference format.
- Deterministic direct seeks and continuity across 30-second exports; no reset pose, camera, label, or narration at file boundaries.
- Fidelity to the selected script without importing source-film plots, costumes, props, quotes, dates, or branding.

Use the media/frame/audio validation and bounded repair rules in `AGENTS.md`. If the supplied assets or approved template cannot achieve a required shot, identify the gap; do not silently substitute a different style or claim a polished result. Keep the style reusable across episodes while allowing their locations, artifacts, costumes, emotional register, and story content to vary.

## 12. Reference still index

The following source descriptions are an index for visual study, not a required shot list. Names such as “betrayer,” “raid,” and “prison” describe the reference film only. Any source-film text or disclosure mentioned in a description is not a requirement to repeat it. Motion-speed notes in the original index are source-analysis claims, not new output settings.

| # | File | What to learn |
|---|---|---|
| 01 | `refs/01_wireframe_build_in_exterior.jpg` | A wireframe plus point cloud assembling the building in black void |
| 02 | `refs/02_crane_topdown_dateline.jpg` | Top-down crane on the entrance plaza, a small walking figure, the "2015" dateline with red glow |
| 03 | `refs/03_high_angle_through_glass_entry.jpg` | Shooting through steel and glass framing; the mannequin enters the frame edge |
| 04 | `refs/04_ots_phone_in_hand.jpg` | Over-the-shoulder onto the phone in the hand, glossy collar, DOF |
| 05 | `refs/05_macro_phone_screen_unknown_number.jpg` | Macro on a self-made call UI, shallow DOF |
| 06 | `refs/06_low_angle_hero_suit.jpg` | Low-angle hero of the suit mannequin, glass wall, reflections on the head |
| 07 | `refs/07_topdown_through_glass_floor.jpg` | God's-eye view through a glass balustrade, slow vertical drift (10.7 px/s) |
| 08 | `refs/08_macro_phone_at_ear.jpg` | Macro: glossy plastic ear and hand holding the phone |
| 09 | `refs/09_wide_low_angle_tile_floor.jpg` | Wide on the tiles, the figure in the lower third, negative space; "AI generated voice" tag top-right |
| 10 | `refs/10_symmetric_frontal_lobby.jpg` | A symmetrical institutional wide with a curtain wall behind |
| 11 | `refs/11_street_police_car_tableau.jpg` | Street arrest tableau: police car, distant realistic officers, mannequins in hoodies |
| 12 | `refs/12_dark_map_locator.jpg` | Dark map with a red grid; the start of the MAP_DIVE |
| 13 | `refs/13_wireframe_city_flythrough.jpg` | Wireframe terraces mid-flight with banking roll |
| 14 | `refs/14_textured_terraced_street.jpg` | The same street resolved into photoreal brick, overcast HDRI |
| 15 | `refs/15_fly_to_window_transition.jpg` | Fly-through approaching the lit window (motion blur) |
| 16 | `refs/16_bedroom_monitor_glow.jpg` | Night room lit by a purple monitor, RGB tower, hoodie fabric |
| 17 | `refs/17_name_label_scramble.jpg` | Frozen pose (hand on head, phone) with the name label mid-scramble |
| 18 | `refs/18_macro_desk_props_dof.jpg` | Macro props on the desk, extreme bokeh, name label |
| 19 | `refs/19_red_grid_stylised_void.jpg` | Register C: the mannequin at a desk in red-grid void with floating red particles |
| 20 | `refs/20_chapter_card_grid.jpg` | Chapter card on the black-and-red grid |
| 21 | `refs/21_exterior_window_dateline.jpg` | House exterior at dusk, a lit window, "Virginia, 2008" |
| 22 | `refs/22_room_wide_dateline.jpg` | Inside after the fly-through: wide bedroom, mural wall, dateline |
| 23 | `refs/23_behind_shoulder_name_label.jpg` | Behind-the-head onto dual monitors, red tee weave, label scramble |
| 24 | `refs/24_dog_insert_shallow_dof.jpg` | Real textured dog insert, foreground chair blur |
| 25 | `refs/25_three_quarter_back_room.jpg` | 3/4 back wide: bookshelves, poster, the full room dressed |
| 26 | `refs/26_red_lowkey_profile.jpg` | Low-key red-lit profile, the plastic taking on the coloured light |
| 27 | `refs/27_macro_hand_on_mouse.jpg` | Glossy mannequin hand on a gaming mouse, RGB keys bokeh |
| 28 | `refs/28_ecu_keyboard_hands.jpg` | ECU of the fingers on an RGB keyboard, a razor-thin focus plane |
| 29 | `refs/29_red_grid_node_diagram.jpg` | Botnet node diagram: white icons, white links, red grid |
| 30 | `refs/30_black_void_spotlight_stage.jpg` | Register D: spotlight pools on a black floor, figure at a desk |
| 31 | `refs/31_front_medium_with_dog.jpg` | **Best mannequin + clothing material ref** (glossy skin, cotton tee, denim) |
| 32 | `refs/32_wide_room_dog_foreground.jpg` | A wide with a soft foreground occluder (the dog) |
| 33 | `refs/33_hard_drive_foreground_insert.jpg` | Stakes object (hard drive) in the foreground, typing hands behind |
| 34 | `refs/34_profile_screen_glow.jpg` | A dark profile lit only by the red screen glow |
| 35 | `refs/35_wireframe_interior_build_in.jpg` | Wireframe apartment furniture assembling before the reveal |
| 36 | `refs/36_warm_daylight_apartment.jpg` | Warm blinds daylight, wood, sofa; the warm palette exception |
| 37 | `refs/37_office_high_angle_blue.jpg` | Blue office, high angle, pendant lamps in the foreground |
| 38 | `refs/38_foliage_foreground_office.jpg` | Shooting through out-of-focus plant leaves |
| 39 | `refs/39_backlit_window_ecu.jpg` | ECU against a blown window, the blue shirt mannequin |
| 40 | `refs/40_studio_set_silhouettes.jpg` | Interview set: cyclorama, lights, camera, black silhouette crew |
| 41 | `refs/41_fisheye_webcam_pov.jpg` | Fisheye webcam POV, circular vignette |
| 42 | `refs/42_map_dateline_region.jpg` | UK map, highlighted county, "2015" dateline |
| 43 | `refs/43_hoodie_bright_window_room.jpg` | Day interior: green hoodie fleece texture, door, window light |
| 44 | `refs/44_split_two_rooms_cutaway.jpg` | Dollhouse split: two rooms, two hackers in one frame |
| 45 | `refs/45_high_angle_room_overhead.jpg` | High-angle overhead of the room, wooden floor, the figure on the phone |
| 46 | `refs/46_tactical_team_living_room.jpg` | Realistic tactical officers (faces hidden), low-key |
| 47 | `refs/47_suit_on_couch_dark.jpg` | The suit mannequin slumped on a couch in the dark: posture acting |
| 48 | `refs/48_topdown_desk_night.jpg` | Top-down at night onto the desk and the mannequin head |
| 49 | `refs/49_dark_room_window_wide.jpg` | Isolation wide: a moonlit window grid, the figure small |
| 50 | `refs/50_red_tunnel_dream.jpg` | Register C: red monochrome tunnel, red mannequin |
| 51 | `refs/51_topdown_alley_red.jpg` | Red top-down alley, small walking figures, orange lamp |
| 52 | `refs/52_ots_alley_confrontation.jpg` | Over-the-shoulder confrontation with the low-poly figure |
| 53 | `refs/53_lowpoly_faceted_betrayer.jpg` | Faceted dark betrayer with a cyan rim, arms crossed |
| 54 | `refs/54_tactical_hallway_stack.jpg` | Raid: tactical stack at the door, warm hallway, cove LEDs |
| 55 | `refs/55_tactical_doorway_flashlight.jpg` | Flashlight-lit rifle entering the room |
| 56 | `refs/56_frozen_hands_on_head.jpg` | **Signature frozen pose**, the camera orbiting at 164 px/s |
| 57 | `refs/57_ots_decrypt_bar_screen.jpg` | Orbit continues behind the head onto the decrypt progress bar |
| 58 | `refs/58_hallway_arrest_wide.jpg` | Wide corridor: the mannequin led out between agents |
| 59 | `refs/59_gloved_hand_hard_drive.jpg` | Payoff insert: a gloved hand takes the hard drive |
| 60 | `refs/60_prison_cell_medium.jpg` | Orange jumpsuit mannequin behind bars |
| 61 | `refs/61_prison_block_wide.jpg` | Wide cell block, teal and sodium light |
