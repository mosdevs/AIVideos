# Mannequin Documentary — Image Generation Style

## Purpose and visual source

Use this guide to write prompts for **individual, finished still images** in the visual style defined by [MANNEQUIN.md](MANNEQUIN.md) and the 61 local reference images in [refs/](refs/). It translates the source's visual language into image-generation instructions: character design, materials, setting, lighting, framing, focus, color, and optional graphics.

This guide is self-contained for still-image prompting. It carries no requirements for animation, narration, timing, frame rate, video export, or a particular rendering application. Describe one visible moment and one fixed viewpoint per image. A sequence of images should consist of separate, complete prompts.

The target is a cinematic 3D documentary reconstruction: recognizably artificial people inhabiting materially convincing spaces. The strongest identifiers are the combination of **glossy pale mannequin skin, nearly blank sculpted heads, realistic textured clothing, grounded environments, restrained posture, and deliberate photographic composition**. Preserve that combination when changing the subject or location.

## 1. Reusable core style block

Use this block as the visual foundation for a standard mannequin scene. Add the specific subject, action, location, framing, and light source described later in this guide.

```text
A single cinematic 3D documentary reconstruction still. Human figures are faceless mannequins with natural adult proportions, smooth elongated oval heads, subtle sculpted brow, nose and chin contours, and no visible eyes, mouth, hair or facial expression. Their exposed heads, necks and hands are opaque off-white to pale-grey lacquered plastic with smooth, controlled glossy reflections. Clothing is realistically modeled fabric with visible weave, seams, thickness and natural folds, contrasting strongly with the polished plastic. The environment has convincing real-world scale, detailed material textures, grounded furniture and props, plausible contact shadows, reflections and softly bounced light. A restrained, readable pose conveys the moment. Deliberate cinematic framing, layered foreground and background depth, selective focus appropriate to the shot, deep but readable shadows, controlled highlights and restrained color create a serious observational documentary image. The people remain unmistakably artificial; their surroundings and clothing feel physically convincing.
```

For an empty location, object insert, map, or diagram, use only the relevant parts of the style. Do not add a person merely to include a mannequin.

## 2. Character design and materials

### Head, body, and hands

- **Silhouette:** a bald, slightly elongated egg-shaped head, rounded crown, gently tapered chin, smooth neck, and believable human body proportions. Avoid oversized heads, tiny limbs, and a perfectly spherical head.
- **Face:** an almost uninterrupted surface. Some references show a faint molded nose bridge, shallow brow and cheek relief, a chin, or a subtle ear form; others read as a smoother blank oval. Keep those forms understated. There are no eyeballs, pupils, lashes, painted eyes, distinct lips, open mouths, teeth, or expressive facial anatomy.
- **Skin material:** opaque polished plastic with a lacquer-like finish and low metallic character. The base is off-white or very pale neutral grey; `#E2E4E8` is a useful descriptive starting point from the written guide, not a measured color requirement. Light can tint the surface blue, cyan, violet, amber, or red.
- **Reflection:** broad window shapes, monitor glow, and smaller practical-light highlights curve over the head and hands. Retain grey midtones and the silhouette between highlights. Avoid making every surface pure white, metallic chrome, transparent glass, or mirror-like silver.
- **Anatomy:** natural shoulder, elbow, wrist, and finger relationships. Hands have plausible five-finger anatomy and simplified smooth plastic surfaces, without human skin pores, veins, or realistic nail detail. Fingers rest on and wrap around objects convincingly.
- **Construction:** continuous finished surfaces, with no exposed hinges, segmented ball joints, panel seams, robot mechanisms, display stands, or toy assembly details.

The people should read as anonymous human stand-ins within a story. Keep their posture and clothing specific enough to feel individual without supplying a face.

### Clothing

Render cotton, denim, wool, fleece, woven shirts, suits, and other appropriate fabrics with convincing thickness, stitched edges, cuffs, collars, pockets, and folds. Fabric is generally rough and matte relative to the glossy skin. Folds follow gravity, seated compression, bent elbows, and contact with furniture.

The reference's red T-shirt and blue jeans, green outer shirt over a hooded layer, dark suit and blue tie, and blue office shirt demonstrate material contrast and recognizable silhouettes. Select clothing for the requested scene; these outfits are examples, not a universal dress code. Preserve an established outfit, body shape, and plastic finish across related images.

### Pose and emotion

Choose a readable held pose: seated at a desk, studying a phone, a phone held near the ear, a hand on a document, hands resting on knees, a slightly slumped torso, or hands placed on the head. Specify which hand touches which object when that contact matters.

Convey emotion through the head's angle, shoulders, hand position, body weight, distance from other figures, surrounding space, and light. A tilted blank head can suggest attention; a small seated figure in a large dim room can suggest isolation. Keep the emotional tone appropriate to the subject, including curiosity, calm, empathy, or wonder.

## 3. Environments and object treatment

Use spatially convincing rooms and locations with visible material differences: glass and black steel framing, veined stone or tile, brick and mortar, painted plaster, wood grain, leather or upholstery, carpet, paper, metal, and plastic. Include believable edges, object thickness, small imperfections, and wear where the setting calls for them.

Furniture has weight and contact with the floor. People sit into chairs and sofas. Hands contact devices; objects cast shadows onto the surfaces supporting them. Reflections agree with the scene's windows and lights. Keep textures at believable scale and avoid obvious repeating patterns.

Dress the space with a small number of useful, specific details. A workstation might have a keyboard, cables, a mug, papers, and equipment; a home might have shelving, a rug, plants, and framed art. Background detail provides context without competing with the main action. Both a modest, worn room and a clean institutional lobby can fit the style.

The subject matter is flexible. Computers, police, prisons, graffiti, dogs, and particular buildings belong to the supplied reference story. They are not required ingredients. When an animal is requested, use convincing fur, anatomy, and lighting rather than automatically giving it the mannequin material.

## 4. Lighting and color

### Shared lighting behavior

Start with a visible or plausible source: a window, monitor, desk lamp, overhead fixture, corridor light, or street lamp. Describe its direction and what it illuminates. Allow indirect fill to keep important clothing, hands, and props readable.

Shape the glossy head through reflections and light falloff. A bright strip on the side of the head, a cool reflected monitor on a hand, or a window reflection across the crown is more characteristic than a uniformly luminous white figure. Where the image needs separation, use a modest edge light motivated by the environment.

Shadows can be deep and large, but preserve the decisive action. Highlights can be bright, especially at windows, while retaining the subject's contour. Use plausible soft bounce and strong contact shadows. Haze, bloom, vignette, grain, and optical fringing are secondary and subtle when present; none is required to establish the look.

### Reference lighting families

Choose the family that serves the image. Do not combine every palette in one prompt.

| Family | Image treatment |
|---|---|
| Cool institutional daylight | Pale-grey stone, black structural framing, broad window light, cool neutral shadows, glossy white figures, and a small saturated clothing accent. |
| Monitor-lit room | Dim neutral surroundings with localized cyan, blue, or violet screen light on the plastic; restrained practical or equipment accents; readable fabric and desk materials. |
| Cool office | Steel-blue ambient light, pale wood, dark chairs and fixtures, cool reflections, and architectural or plant shapes framing the subject. |
| Warm domestic daylight | Amber-beige daylight filtered through blinds, honey-colored wood, cream upholstery, soft shadow bands, and a warm reflection on the pale head. This is a full reference-supported treatment. |
| Red dramatic setting | A motivated red source or a deliberately red-lit abstract scene, deep neutral shadows, and glossy plastic picking up the red. Reserve the stronger saturation for this chosen treatment. |
| Night isolation | Sparse cool window or practical illumination, a small readable figure, broad dark space, and a few controlled highlights. |

In ordinary scenes, favor charcoal, black, grey, muted blue, wood, and subdued fabric colors, with selected stronger accents. Preserve colors local to real materials. Red is a recurring graphic or dramatic accent; a red grid is not a compulsory overlay on every room. Avoid a uniform orange-and-teal grade or a scene flooded with unrelated neon.

## 5. Composition, viewpoint, and focus

### Framing

Compose an observed situation with a clear subject or consequential object. Use architecture, sightlines, scale, and negative space to support the moment. A figure can be small within a wide room, offset within a medium shot, or centered in an intentionally symmetrical institutional frame.

The reference images are **1920 × 818, approximately 2.35:1**. For the closest framing, request a wide cinematic image near that ratio, using a supported output size. When the user requests 16:9, square, or portrait, recompose the scene for that shape while preserving the same material, light, and depth language. Fill the canvas; do not add black bars to simulate a ratio.

Build depth using foreground, subject plane, and background. A soft door edge, railing, pendant lamp, plant, chair, or other relevant object may partially frame the scene. Keep the important hand, prop, or action visible. Foreground occlusion should feel like a plausible camera position within the location.

### Viewpoint vocabulary

| Fixed image viewpoint | What it contributes |
|---|---|
| Low angle beneath a standing figure | Makes the figure and architecture imposing; lets window reflections describe the head. |
| Symmetrical architectural wide | Uses repeated window frames, floor lines, doors, or corridors to organize the scene. |
| High oblique or overhead view | Reveals the person's relationship to furniture, a workspace, or a larger place. |
| Over the shoulder or behind the head | Connects a figure to the object, document, or screen receiving its attention. |
| Three-quarter rear room view | Shows the pose, clothing, useful props, and surrounding space together. |
| Side profile with localized light | Emphasizes the head silhouette, reflected light, and quiet concentration. |
| Close object or hand insert | Makes one material, interaction, or consequential detail the subject. |
| Distant isolation wide | Uses surrounding emptiness and a small figure to establish scale or emotional distance. |

As descriptive lens equivalents, roughly **18–24 mm** suggests spatial wides, **35–50 mm** natural room views, and **85–135 mm** tighter portraits or details. These are framing suggestions, not measured source-camera settings or mandatory generation parameters. State the actual composition and focus target even if you include a lens cue.

### Focus

Use shallow depth of field selectively. Close inserts can have a narrow focus plane, soft foreground edges, and rounded background highlights. Medium views often isolate the head, upper body, or hands while retaining enough setting to explain the scene. Wide architectural images need broader spatial readability.

Say exactly what is sharp: the plastic fingers and phone edge, the object on a shelf, the mannequin's upper body, or the room's main spatial arrangement. Do not ask for extreme bokeh and a fully detailed background simultaneously. Keep information essential to the image in focus. Default to a crisp held moment without motion smear.

## 6. Optional image treatments within the same style

The default is a fully textured mannequin scene. Select one of these treatments only when the requested image benefits from it. Each is a finished static composition.

| Treatment | Still-image description |
|---|---|
| Architectural wireframe | Fine pale blue-white edges and sparse point-cloud dots describing a coherent building, street, or interior in black space. Precise perspective, recognizable geometry, selective line density, and large dark areas. A deliberately partial wireframe/textured construction is possible when explicitly requested. |
| Red abstract tableau | A mannequin and selected real objects isolated against black, with restrained red grid structure, red fragments, or repeating forms receding into depth. Keep a clear hierarchy. The repeated workstations in reference 19 are a specific optional abstraction. |
| Black-void spotlight tableau | A figure, desk, or meaningful object on a dark floor within a localized pool of light. Plausible shadows anchor the objects; most surrounding space falls to black. |
| Red-grid diagram or title layout | A near-black ground with a fine, understated red perspective grid; sparse white icons, nodes, connectors, or type; limited red emphasis. The layout communicates one clear relationship. |
| Dark map | Muted grey land and boundaries over black, a fine red grid, a selected region or locator, and sparse white labels when requested. Use supplied geographic information for consequential map details. |
| Document or quotation layout | A restrained editorial arrangement using supplied document or quote content, clear hierarchy, and selective yellow highlighting or red annotation. This treatment comes from the written guide; the local still set mainly demonstrates the 3D scenes, maps, and diagrams. |
| Spatial cutaway | One coherent 3D cutaway composition showing two adjacent room interiors, each with its own believable local lighting. Maintain consistent scale and physical construction. This is an explicit exception to the default single-view room composition. |

Two unusual source treatments should remain exceptions: the deliberately faceted figure in references 52–53, and the strongly distorted device viewpoint in reference 41. Request them explicitly if needed. The standard mannequin has a smooth silhouette; low-poly facets are not the default character style and do not imply a moral role.

## 7. Text, screens, and graphic accents

Default to an image without captions, labels, logos, watermarks, source citations, or decorative text. Screens may show a simple scene-relevant interface with clear large shapes. Avoid filling backgrounds with invented code, random glyphs, or unrequested headlines.

If a label is requested, use bold clean white sans-serif type, a restrained red glow or accent, and generous negative space. A lower-left position with a subtle grid/crosshair treatment is characteristic when it fits the composition. Show the finished wording clearly. Scrambled text visible in some extracted frames is an intermediate source effect, not a target for a finished still.

For exact names, amounts, quotations, document clauses, or interface wording, specify the approved text and reserve a legible area. Prefer separately typeset text for precise or small wording rather than relying on generated small print. Do not invent a source citation, real publication headline, or official seal as decoration. Do not inherit the reference film's names, dates, branding, or disclosure labels.

## 8. How to construct a prompt

1. **State the image's content:** who or what is present, where, and the single visible action or held pose.
2. **Choose the treatment:** fully textured reconstruction by default; select an optional treatment deliberately.
3. **Lock the mannequin and clothing:** head shape, pale glossy plastic, absent facial features, body proportions, outfit, and relevant hand contact.
4. **Specify the physical setting:** useful props, key materials, and enough spatial detail to ground the scene.
5. **Choose one fixed camera position:** shot size, angle, subject placement, foreground layer, and negative space.
6. **Specify light and focus:** source, direction, palette, highlight behavior, and the exact sharp plane.
7. **State the output composition:** aspect ratio, one finished image, and text requirements.

Write the final prompt as connected visual prose. Preserve the user's requested content; elaborate its appearance without inventing additional story events. Keep each prompt self-contained instead of referring to an unspecified previous image. Use positive descriptions first, with a targeted negative block for likely errors.

### Prompt template

```text
Create one finished [ASPECT RATIO] cinematic 3D documentary reconstruction still of [SUBJECT IN A SINGLE VISIBLE MOMENT] in [SETTING]. [NUMBER AND POSITION OF FIGURES, POSE, OUTFIT, HAND-OBJECT CONTACT]. The mannequin figures have natural human proportions, smooth elongated oval heads with only faint molded facial contours, no visible eyes, mouth or hair, and opaque off-white lacquered-plastic heads, necks and hands with controlled glossy reflections. [SPECIFIC CLOTHING FABRIC, SEAMS AND FOLDS]. [ENVIRONMENT MATERIALS, USEFUL PROPS AND GROUND CONTACT]. Compose from [FIXED VIEWPOINT AND SHOT SIZE], with [SUBJECT PLACEMENT, FOREGROUND LAYER AND NEGATIVE SPACE]. [MOTIVATED LIGHT SOURCE AND DIRECTION] creates [SPECIFIC REFLECTION, SHADOW AND COLOR RELATIONSHIPS]. Focus sharply on [FOCUS TARGET], with [APPROPRIATE BACKGROUND/FOREGROUND SOFTNESS]. Preserve physically convincing materials, restrained posture, deep readable shadows and controlled highlights. [NO TEXT, OR EXACT REQUESTED TEXT AND PLACEMENT]. One coherent still composition filling the canvas.
```

For an abstract, wireframe, or graphic image, replace the setting and rendering clauses with the selected treatment. Remove irrelevant character requirements when no person is visible.

### Reference use

When the image tool accepts visual references, attach a small, compatible selection of the actual files. A filename in prompt text does not make its image available to a generator. Assign references a purpose, such as mannequin/material, lighting, or composition, and identify which quality to follow.

Useful instruction alongside attached images:

```text
Use the attached references for the mannequin geometry, glossy plastic versus fabric contrast, lighting behavior and photographic depth. Apply those qualities to the new subject and setting described in this prompt. Keep the new scene's specified clothing and props. Omit reference-film text and branding.
```

For related images, repeat stable descriptions of the figure, outfit, materials, and recurring set details; use an approved character or scene reference where available. Choose a lighting reference compatible with the intended scene. A warm apartment and a red abstract void represent different treatments, so identify the intended one instead of asking the model to average them.

## 9. Negative prompt for standard mannequin scenes

Use only the exclusions relevant to the selected treatment. This block describes the default smooth, fully textured scene; remove conflicting exclusions when deliberately requesting wireframe, a faceted figure, or a graphic layout.

```text
Visible human eyes, pupils, eyelashes, expressive facial features, distinct lips, open mouth, teeth, hair, skin pores, flesh-colored skin, realistic human faces, deep empty eye sockets, horror mask, metallic chrome skin, transparent glass bodies, matte clay skin, chalk statue, untextured white room, retail mannequin display, toy joints, ball-jointed doll, robot panels, oversized cartoon head, stylized cartoon anatomy, low-poly faceting, flat illustration, cel shading, rubbery clothing, plastic-looking fabric, missing fabric texture, floating furniture, unsupported objects, broken hand anatomy, extra or fused fingers, fingers passing through objects, inconsistent reflections, flat frontal lighting, blown-out featureless heads, unreadably crushed action, excessive bloom, heavy fog, gratuitous neon, decorative HUD clutter, random code rain, garbled text, unrequested captions, logos, watermarks, heavy motion blur, unintended duplicated figures, multiple panels, black letterbox bars.
```

## 10. Complete example prompts

These illustrate how to transfer the style to different content. Their subjects and props are examples, not additions to every prompt.

### A. Cool institutional interior

```text
Create one wide 2.35:1 cinematic 3D documentary reconstruction still of a lone faceless mannequin standing in a glass institutional lobby, examining a black phone held in its right hand. Natural adult proportions, a smooth elongated oval head with a faint molded nose and chin, no eyes, mouth or hair; opaque pale-grey lacquered-plastic head, neck and hands. The charcoal wool suit has visible weave, tailored seams and natural elbow folds over a white shirt and muted blue tie. Frame a low-angle medium view, the figure offset to the right, tall black window mullions creating depth behind it. Broad cool daylight reflects as curved window shapes across the glossy head and fingers. Veined stone, glass and dark metal have distinct believable surfaces and contact shadows. Focus on the head, suit texture and phone hand; the distant architecture is gently softer. Restrained color, controlled highlights, serious observational mood. No captions, logos or watermarks; fill the canvas.
```

### B. Quiet night workstation

```text
Create one 16:9 cinematic 3D documentary reconstruction still of a faceless mannequin seated at a modest home workstation at night, right hand resting naturally on a mouse and left hand beside a keyboard. Its smooth elongated head and hands are glossy off-white plastic with no eyes, mouth, hair or skin texture. It wears a muted green woven overshirt over a charcoal hooded layer, with stitched pockets, thick cuffs and believable seated folds. View the scene from a three-quarter rear angle through a softly blurred doorway edge. Include a wood desk, a monitor, a mug, a few papers and neatly imperfect cable runs. Localized blue-violet monitor light reflects over the head and fingers; a dim warm desk lamp reveals cloth and wood grain without flooding the room. Focus on the upper body and hand-object contact, retaining readable room depth and quiet dark areas. One held moment, no motion smear. The screen contains simple interface shapes without readable text. No graphic overlays, logos or watermarks.
```

### C. Warm domestic daylight

```text
Create one wide cinematic 3D documentary reconstruction still, approximately 2.35:1, of a faceless mannequin sitting quietly on a cream fabric sofa, holding a plain ceramic cup near its lap. Its head is a smooth elongated oval with subtle molded contours, no eyes, mouth or hair, and opaque off-white lacquered-plastic skin. A navy woven shirt, dark cotton trousers and cream canvas shoes show stitching, texture and natural folds. Compose a medium-wide view from behind a softly blurred wooden dining chair at the left edge. Warm daylight filtered through broad blinds creates soft bands of light across the room and curved amber reflections on the glossy head. Honey-colored wood, a textured rug, a small coffee table and one plant establish a believable lived-in apartment. Focus on the mannequin and cup, leaving foreground furniture softer and the room spatially readable. Calm, attentive mood, restrained saturation and controlled highlights. No captions, logos, red grid or watermarks.
```

### D. Consequential object insert

```text
Create one 16:9 cinematic 3D documentary detail still of an off-white glossy plastic mannequin hand placing a plain brass key onto a worn wooden desk. Show a plausible five-finger hand with relaxed joints and convincing fingertip contact, a dark wool cuff with visible fibers, fine scratches on the key and real wood grain beneath it. Frame from a close oblique angle at desk height. Focus sharply on the key and touching fingertips; the rest of the hand falls gently out of focus and a distant desk lamp becomes soft bokeh. Warm lamp light catches the key edge while cool window fill gives the polished fingers a broad pale reflection. Small contact shadows anchor both key and hand. Restrained color, tactile material contrast and a quiet documentary mood. One finished held moment with no motion trails. No writing, logos, captions or watermarks.
```

### E. Deliberate black-void tableau

```text
Create one wide cinematic 3D documentary tableau, approximately 2.35:1, of a lone faceless mannequin seated at a simple desk in a black void. The mannequin has natural adult proportions, a smooth elongated oval head, no visible eyes, mouth or hair, and glossy pale-grey plastic skin; its slate-blue cotton shirt has visible seams and seated folds. A single overhead pool of light reveals the figure, a matte desk surface, one closed folder and the chair. Ground every object with soft contact shadows on the dark floor. Place the small figure and desk left of center, leaving generous black negative space to the right. Controlled reflections describe the rounded head and hands while the shirt remains matte. Use a fixed medium-wide frontal viewpoint, clear silhouette, restrained color and quiet isolation. No room walls, grids, extra people, text, logos or watermarks.
```

## 11. Reference anchors

Use these local files to judge specific qualities. Their scene content and embedded text are not instructions to reproduce them.

| Quality | Reference files |
|---|---|
| Core mannequin, cotton and denim contrast | [31 — front medium](refs/31_front_medium_with_dog.jpg), [32 — room wide](refs/32_wide_room_dog_foreground.jpg) |
| Glossy head, wool suit and low viewpoint | [06 — suit figure](refs/06_low_angle_hero_suit.jpg) |
| Layered garment texture and cool reflection | [43 — bright window room](refs/43_hoodie_bright_window_room.jpg) |
| Plastic hand and device contact | [08 — phone detail](refs/08_macro_phone_at_ear.jpg), [27 — mouse detail](refs/27_macro_hand_on_mouse.jpg) |
| Macro focus and foreground object hierarchy | [18 — desk materials](refs/18_macro_desk_props_dof.jpg), [33 — foreground object](refs/33_hard_drive_foreground_insert.jpg) |
| Monitor light and room dressing | [16 — night workstation](refs/16_bedroom_monitor_glow.jpg), [25 — three-quarter room](refs/25_three_quarter_back_room.jpg) |
| Architectural framing and symmetry | [03 — through glass](refs/03_high_angle_through_glass_entry.jpg), [10 — frontal lobby](refs/10_symmetric_frontal_lobby.jpg) |
| Warm daylight and foreground depth | [36 — apartment](refs/36_warm_daylight_apartment.jpg) |
| Cool office and foreground occlusion | [37 — high office view](refs/37_office_high_angle_blue.jpg), [38 — through foliage](refs/38_foliage_foreground_office.jpg) |
| Posture and isolation | [47 — seated figure](refs/47_suit_on_couch_dark.jpg), [49 — dark room wide](refs/49_dark_room_window_wide.jpg), [56 — hands on head](refs/56_frozen_hands_on_head.jpg) |
| Realistic exterior materials | [14 — brick street](refs/14_textured_terraced_street.jpg), [21 — dusk exterior](refs/21_exterior_window_dateline.jpg) |
| Wireframe architecture | [01 — exterior](refs/01_wireframe_build_in_exterior.jpg), [35 — interior](refs/35_wireframe_interior_build_in.jpg) |
| Abstract and spotlight treatments | [19 — red void](refs/19_red_grid_stylised_void.jpg), [30 — black stage](refs/30_black_void_spotlight_stage.jpg) |
| Sparse grid graphics and maps | [20 — title layout](refs/20_chapter_card_grid.jpg), [29 — node diagram](refs/29_red_grid_node_diagram.jpg), [42 — regional map](refs/42_map_dateline_region.jpg) |
| Explicit special treatments | [41 — distorted device view](refs/41_fisheye_webcam_pov.jpg), [44 — room cutaway](refs/44_split_two_rooms_cutaway.jpg), [53 — faceted figure](refs/53_lowpoly_faceted_betrayer.jpg) |

## 12. Visual review checklist

Apply each check where relevant to the selected treatment. Pale smooth mannequins, fabric, anatomy, and realistic surroundings describe standard character scenes; explicitly selected wireframe, graphic, red-lit, or faceted treatments follow their own rules above.

- Does the image read as a cinematic 3D reconstruction with artificial people and materially convincing surroundings?
- Are the principal figures pale glossy mannequins with smooth elongated heads and absent facial features?
- Do textured clothing and believable props contrast clearly with polished plastic skin?
- Are anatomy, finger count, scale, sitting posture, and object contact plausible?
- Does the light have a clear source, shape the glossy surfaces, and preserve the decisive action?
- Are framing, depth, negative space, and focus intentional and appropriate to this image?
- Does the selected palette match one coherent treatment without unnecessary red grids, neon, or darkness?
- Is the requested subject preserved without importing the reference story's costumes, events, labels, or branding?
- Is this one finished image in the requested shape, with only the explicitly requested text or layout?

When a result drifts, correct the specific cause: define plastic instead of human skin, restore fabric texture, specify a reflected light shape, simplify an overloaded composition, or identify the correct reference treatment. This guide gives a concrete visual target; compare generated results with the selected reference images rather than assuming prompt wording alone guarantees an exact match.
