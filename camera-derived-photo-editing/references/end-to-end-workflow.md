# Codex-Owned End-to-End Photo Workflow

## Operating Contract

Own the complete workflow inside Codex. Handle source discovery, inventory, sorting, selection, AI art direction, target analysis, application operation, iterative retouching, export, visual QA, delivery, and documentation.

Do not convert routine application work into instructions for the user. Operate Lightroom, Camera Raw, Photoshop, the image model, and local QA tools directly. Request user action only when blocked by authentication, licensing, unavailable software, missing source files, or another external condition that cannot be resolved safely.

Keep one image active at a time. Finish, reclassify, or reject the active image before starting model work or editing on the next image.

## Phase 0: Preflight

1. Read the collection `WORKFLOW.md`, `selection-manifest.md`, and existing recipe for the active image.
2. Confirm the source folder and delivery folders.
3. Inventory source formats, dimensions, color profiles, orientation, and duplicate groups.
4. Prefer RAW files when both RAW and JPEG exist. Treat JPEG-only sources as lower-latitude originals without pretending that a 16-bit working conversion restores lost sensor data.
5. Confirm the installed editing applications and available app-control capability.
6. Load and follow the available image-generation skill for AI reference creation.
7. Load and follow the available computer-use skill when operating Lightroom, Camera Raw, Photoshop, or another local GUI application.
8. Preserve the untouched camera source.

## Phase 1: Sort And Select

Build a contact sheet or equivalent overview for the collection, then inspect likely candidates at crop level.

Group near-duplicates by scene and moment. Select at most the strongest technical representative unless separate frames convey meaningfully different moments.

Judge every candidate on both artistic strength and editability:

- expression, gesture, timing, subject clarity, and composition
- focus and motion blur on every important face
- real eye, hair, skin, hand, clothing, and focal-object detail
- highlight clipping and shadow recoverability
- obstruction, awkward cropping, and distracting overlaps
- whether a stronger duplicate contains the same moment

Assign one status before model work:

- `camera-editable`: sufficient real detail exists for a full-resolution editorial final
- `ai-assisted-retouch-needed`: the moment is valuable, but important detail requires reconstruction
- `reject`: weak, redundant, awkward, or technically incapable of an excellent result

Do not select a frame because an image model could rebuild it. Selection for the pure track must be justified by the camera pixels.

## Phase 2: AI Art Direction

Generate references only for the active selected image.

Create a strict reference first. Require exact identity, people count, pose, expression, clothing, setting, crop, and event context. Ask for realistic high-end documentary or editorial photography with natural skin, controlled practical lighting, intentional subject separation, and no fake bokeh or changed anatomy.

Create a creative-ceiling reference only when useful. Use it to explore the strongest mood, color, and presentation direction. Do not treat its reconstructed details or geometry as a literal target.

Save references under the active image ID and copy approved references into the collection's `ai reference` delivery folder.

## Phase 3: Build The Regional Edit Map

Compare the source and strict reference visually. Record the target before editing.

For each relevant region, record current state, target state, planned tool, and whether the change is camera-editable:

- overall exposure and contrast
- white balance and color cast
- primary subject luminance
- background luminance and distraction level
- facial skin tone and texture
- eyes and catchlights
- teeth and lips
- beard or goatee
- hair
- clothing
- hands, jewelry, instrument, drink, phone, or other focal object
- practical lights and clipped highlights
- transient blemishes
- crop, rotation, or perspective

Separate photometric changes from synthetic changes. Exposure, color, local contrast, healing from nearby texture, dodge and burn, and moderate noise control are normally camera-editable. Rebuilt eyes, changed expressions, recovered motion-blurred faces, invented hair, and fabricated object detail are not.

## Phase 4: Develop The Camera Source

Use Lightroom or Camera Raw as the first artistic editing surface.

For RAW sources:

1. Apply camera and lens corrections.
2. Apply RAW denoise or detail recovery before masks when useful.
3. Establish white balance, exposure, highlight recovery, shadow depth, tone curve, and base color.

For JPEG-only sources:

1. Open non-destructively and avoid aggressive highlight or shadow recovery that reveals compression damage.
2. Establish a conservative base grade.
3. Move into a 16-bit PSD/TIFF master to reduce additional rounding and banding during later edits.

Use semantic masks for subject, background, individual people, facial skin, body skin, eyes, teeth, lips, beard, hair, clothes, and relevant objects. Refine every automatic mask visually before applying meaningful adjustments.

Complete most tonal and color separation here. Keep skin texture visible. Avoid broad negative-texture or clarity settings that make faces waxy.

## Phase 5: Retouch In Photoshop

Open the developed image as a Smart Object or layered high-bit-depth master.

Use a clear non-destructive layer structure:

1. Camera Raw or Lightroom base
2. Heal and clone cleanup
3. Dodge and burn
4. Skin tone and texture
5. Eyes, teeth, lips, beard, and hair
6. Subject separation
7. Background and distraction control
8. Color grade
9. Output sharpening

Remove transient blemishes with Heal or Clone sampled from real adjacent texture. Preserve permanent features unless the user asks otherwise.

Smooth cheeks by evening low-frequency tone and reducing only distracting texture contrast. Retain believable pores and grain. Never blur the entire face.

Strengthen a beard or goatee with a beard mask, tonal shaping, and existing hair texture. Use Clone sparingly for symmetry only when it remains anatomically plausible and identity-preserving.

Use low-opacity dodge and burn to shape the face, improve eye sockets, control forehead highlights, separate hair, and direct attention. Inspect each pass at both normal viewing size and 100%.

Do not use Generative Fill, Generative Remove, face recovery, or generated model pixels in the pure camera-derived track. When the active workflow authorizes AI-assisted reconstruction, keep the original full-resolution image as the canvas, reconstruct only the necessary regions, blend them non-destructively, match camera grain and color, place the result on a separate labeled track, and document every reconstructed region. Do not substitute the lower-resolution AI art-direction reference as the final by default.

## Phase 6: Iterate Against The Reference

After every meaningful pass:

1. Inspect the actual application canvas.
2. Compare the candidate with the strict reference at equal display dimensions.
3. Update the remaining gap list.
4. Target only one to three visible gaps in the next pass.
5. Disable or revert any layer that makes skin plastic, faces red, highlights painted, texture smeared, edges haloed, or shadows crushed.

Use the reference as an art director, not as a pixel donor. Do not continue stacking filters after a failure mode is visible.

Reclassify to `ai-assisted-retouch-needed` when the strict reference remains better mainly because it reconstructed missing information. Reject when neither track can produce an excellent, believable result.

## Phase 7: Finish And Deliver

Save a layered full-resolution master before export.

Export the camera-derived delivery file from the accepted master:

- retain original dimensions and aspect ratio unless a crop was explicitly selected
- export sRGB for normal delivery
- apply restrained output sharpening at delivery dimensions
- avoid repeated JPEG export cycles
- preserve source ID in the filename

Create QA assets from the actual exported final, not from a preview or intermediate layer stack. Complete the visual acceptance procedure in `visual-qa-and-acceptance.md`.

Copy accepted files into the correct delivery folder. Never mix AI-assisted outputs into the pure `final output` folder.

For AI-assisted delivery, preserve the original canvas dimensions whenever technically possible and inspect every generated-to-camera boundary at 100%. Treat a lower-resolution direct model output as a reference, not a finished rescue, unless the user explicitly requests that format.

Update the per-image recipe and collection manifest immediately. Do not start the next image until the status, paths, QA evidence, and lesson are recorded.

## Blocker Handling

Do not silently substitute a weaker scripted workflow when Lightroom, Photoshop, app control, or image generation is unavailable. Preserve the active state, document the exact blocker, and request only the smallest user action required to continue.

Do not call an image finished because time, tool availability, or iteration count ran out. Use `camera-editable`, `ai-assisted-retouch-needed`, or `reject` truthfully.
