---
name: camera-derived-photo-editing
description: This skill should be used when the user asks to "make these camera photos award winning", "select and edit the good shots", "run the photo loop", "edit this in Lightroom or Photoshop", "use the AI output as a reference", or preserve a full-resolution camera-derived final. It directs Codex to own the complete workflow from sorting and AI art direction through Lightroom/Photoshop retouching, visual QA, export, and documentation.
---

# Camera-Derived Photo Editing

## Non-Negotiables

- Make Codex responsible for the entire operational workflow: inventory, sorting, selection, AI art direction, target analysis, Lightroom/Camera Raw development, Photoshop retouching, iterative comparison, export, visual QA, delivery, and documentation.
- Do not hand routine editing steps back to the user. Operate the available image model, local applications, filesystem, and verification tools directly. Ask for user action only when authentication, licensing, unavailable software, or another genuine external blocker prevents progress.
- Process one image at a time. Do not batch-generate references for several images before finishing the current image.
- Build every output labeled `camera-derived` from the original camera file; never use AI-reference pixels in that track.
- Use AI image-model output only as visual art direction for lighting, mood, retouching direction, crop intuition, and color grade on the camera-derived track.
- Preserve the original resolution and aspect ratio unless the user explicitly asks for a crop.
- Aim for an award-winning shot, not merely a corrected file.
- Do not confuse a good moment with an editable file. A frame can have strong emotion but still be technically unable to reach the award-winning target through camera-derived editing alone.
- Document lessons after each finished image so the next image gets faster and more accurate.
- Visual verification is mandatory. Resolution/metadata checks are never enough to call an edit finished.
- Never call an edit finished when the AI reference is clearly better in a way that matters to the user's goal. Either keep iterating, reclassify the frame, or document the limit.
- Keep the pure camera-derived and AI-assisted tracks separate. Never hide generative reconstruction inside a file labeled as camera-derived.
- Do not use a low-resolution AI reference as the default AI-assisted final. When rescue is authorized, reconstruct only the necessary regions on the original full-resolution canvas, harmonize them with the camera pixels, and preserve the original dimensions whenever technically possible.

## First-Principles Contract

The user's actual target is not a generic Lightroom correction. The target is:

1. Use the image-model output to reveal the best possible taste direction for the real frame.
2. Deliver a final that still reads as a real camera photograph.
3. Close the visible gap only where the camera file contains enough real information to support it.
4. Preserve the camera file's full useful resolution while matching the reference's editable aesthetic qualities.

Treat resolution and recoverable information as different properties. A high-resolution JPEG with motion blur or missed focus can contain less usable subject detail than a smaller generated reference. Conventional editing can transform recorded information but cannot recover detail that was never resolved by the camera.

If the source lacks real recoverable detail because of motion blur, missed focus, heavy underexposure, blocked faces, or extreme noise, local/manual editing cannot honestly recreate what the AI reference invented. Do not keep pushing global contrast, denoise, colorize, CLAHE, wavelet, or sharpening passes until the image looks worse. Reclassify the frame instead.

Use these status classes:

- `camera-editable`: the source has enough real focus, expression, and detail to reach an award-winning/editorial result through camera-derived local editing.
- `ai-assisted-retouch-needed`: the moment is strong, but the image-model reference is better mainly because it invented missing detail or corrected motion/focus. Do not produce this as a normal camera-derived final. Continue on a separate AI-assisted track only when the active workflow authorizes it, and label the output as AI-assisted.
- `reject`: the frame is a weak duplicate, technically too damaged, awkward, or unable to become excellent without becoming fake.

## Sequential Workflow

For each image:

1. Read the folder workflow and selection manifest before acting. Confirm source, working, reference, final, AI-assisted, and QA paths.
2. Inspect the original at preview and crop/detail levels.
3. Classify the source before model work:
   - emotional strength and subject clarity
   - focus/motion blur on faces, eyes, hands, and key objects
   - recoverable shadow/highlight detail
   - whether the best duplicate has stronger technical quality
   - whether the frame can plausibly reach the target without fabricated detail
4. Reject weak duplicates and technically unrecoverable frames before doing model work.
5. Generate references from the current image only after it passes initial triage:
   - strict reference: preserve identity, geometry, pose, expression, environment, and realistic camera limits
   - creative-ceiling reference: show the strongest tasteful editorial direction without becoming the expected literal pixel target
   - when one reference is enough, prefer the strict reference
6. Compare the original with the strict reference and write a regional edit map:
   - subject/focal point
   - exposure and shadow recovery
   - color cast and palette
   - local contrast/detail
   - skin, eyes, teeth, beard, hair, clothing, hands, and focal objects as applicable
   - transient blemishes and retouching needed
   - distractions to suppress
   - changes that are editable from camera pixels
   - changes that depend on invented or reconstructed detail
7. Decide whether the AI-vs-original gap is camera-editable:
   - editable gaps: exposure, color balance, contrast, selective dodging/burning, moderate noise, mild sharpness, distractions
   - non-editable gaps: image-model invented clean faces, rebuilt eyes/teeth, removed real motion blur, changed expression, hallucinated texture, or fixed severe focus errors
   - if the AI reference wins on the core subject because of non-editable gaps, immediately reclassify as `ai-assisted-retouch-needed` or `reject`
8. Develop the camera-derived source in Lightroom or Camera Raw. Prefer a RAW file when available. For JPEG-only sources, preserve the original and move into a 16-bit PSD/TIFF working master without claiming that conversion restores missing RAW data.
9. Use semantic local masks for subject, background, individual people, facial skin, body skin, eyes, teeth, lips, beard, hair, clothing, and focal objects as supported by the installed application.
10. Move the developed image into Photoshop as a Smart Object or layered high-bit-depth master. Perform blemish healing, clone repair, dodge and burn, texture-preserving skin work, color separation, distraction control, and selective sharpening non-destructively.
11. Inspect the actual application canvas after every meaningful pass. Iterate against a written gap list, targeting one to three visible discrepancies at a time.
12. If iterations make the image red, plastic, smeared, painted, hazy, over-sharpened, or visibly worse than the strict reference, revert the failing layer/pass and reassess instead of stacking more corrections.
13. Compare aesthetics at equal display dimensions by downsampling the camera-derived candidate to the strict reference's dimensions. Compare fidelity separately at 100% on the full-resolution candidate.
14. Save a layered full-resolution master, then export a full-resolution sRGB delivery derivative once.
15. Create full-frame and detail-crop QA previews from the final export.
16. Visually inspect the final full frame, every important face, and relevant detail crops before calling it finished.
17. Verify dimensions, aspect ratio, color space, provenance track, filenames, and delivery paths.
18. Save the per-image recipe/lesson note and update the folder manifest before moving to the next image.

Do not proceed to image N+1 until image N has:

- status documented as `camera-editable`, `ai-assisted-retouch-needed`, or `reject`
- AI reference saved if the frame reached model-reference stage
- final camera-derived edit saved if and only if the frame passed as `camera-editable`
- AI-assisted output saved separately only when that track is authorized and visually passes
- AI-vs-final comparison/preview saved when a final is produced
- recipe/lesson note saved
- resolution verified
- full-frame final visually inspected when a final is produced
- face/detail crops visually inspected when a final is produced
- if rejected or reclassified, the reason documented clearly enough that the same failed loop is not repeated
- folder selection manifest updated so finished, pending, rejected, and `ai-assisted-retouch-needed` lists stay current

## Award-Winning Criteria

Before calling an image done, check:

- The subject is unmistakable and emotionally legible.
- The edit preserves the real photographic moment.
- Faces are lifted enough to read, but shadows retain mood.
- Color is intentional, not just orange/blue cast from the room.
- Skin remains human; no plastic smoothing.
- Important edges/details are crisp: eyes, smile, hair, jewelry, hands, or key object.
- Distractions are darkened, softened, cropped, or visually deprioritized.
- The output looks like a deliberate editorial photograph, not a generic filter.
- Face crops are free of retouching artifacts, white blotches, mask seams, haloing, odd sharpening, or unnatural texture.
- Important highlights look photographic, not painted on or pasted over the image.
- The final is not merely less bad than the original; it must be strong enough to show as an intentional finished photograph.
- The AI reference does not obviously win on the core visible qualities the user asked for. If it does, identify whether the gap is editable or non-editable before continuing.

## Sorting And Selection Criteria

When sorting a folder, rank frames by both moment and editability:

- Prefer sharp eyes/faces or intentionally acceptable motion over merely expressive but smeared frames.
- Prefer frames where the subject is readable at crop level, not just in a thumbnail.
- Prefer the best technical duplicate when multiple frames have the same moment.
- Reject or reclassify frames where side faces, eyes, hands, or the focal object are too motion-blurred to survive crop inspection.
- Reject frames that only look good after the image model invents missing detail.
- Keep an `ai-assisted-retouch-needed` list for strong moments that are emotionally worth saving but cannot honestly pass as pure camera-derived edits.
- Do not select too many similar frames just because the scene is good. One excellent final is better than several weak finals.

## Folder Sorting Protocol

Before editing a folder:

1. Build or inspect contact-sheet/preview candidates for the whole folder.
2. Group near-duplicates by scene and moment.
3. For each group, pick at most the strongest technical representative unless multiple frames are meaningfully different.
4. Crop-check the likely subject areas before selecting a frame:
   - eyes and face for portraits
   - every important face for group candids
   - hands, jewelry, instruments, product, or other focal objects when relevant
5. Record why the frame is selected, reclassified, or rejected in the folder manifest.
6. Advance selected `camera-editable` candidates to the reference-directed camera-editing loop. Advance strong `ai-assisted-retouch-needed` candidates only to a separately authorized and labeled rescue loop.

Selection requires both:

- a strong moment, expression, composition, or subject
- enough real camera detail to survive an award-winning camera-derived edit

Do not let an AI reference retroactively justify a weak source file. If the reference succeeds mainly by rebuilding faces, skin, eyes, hands, teeth, hair, or focus, the source was not selected for the pure camera-derived track.

## Reference Gap Gate

Treat the AI reference as a taste target and a stress test, not as the deliverable.

After generating the reference, write down:

- what it improved that local/manual tools can plausibly reproduce from the original pixels
- what it improved by inventing or replacing missing information
- whether the real-camera final can still be excellent without chasing the invented parts

If the answer is no, stop the pure camera-derived loop. Do not keep pushing denoise, blur, sharpening, microcontrast, colorize, or face masks to fake a result. Mark the image `ai-assisted-retouch-needed` or `reject`, and move to the next image.

## Mandatory Visual QA Gate

An image is not finished until the actual final export has been visually inspected.

Minimum QA assets for a finished image:

- AI reference vs final side-by-side
- final full-frame preview
- detail crops from the final export, not only from previews
- metadata/resolution check showing the final preserved the original dimensions unless the user asked for a crop

Detail crops must include the visually important failure points for that frame: eyes, skin, smile/teeth, face edges, hair, hands, jewelry, clothing texture, or focal objects. For group candids, inspect every important face, not only the best-lit face.

Fail the QA gate if any crop shows white blobs, mask seams, plastic skin, painted highlights, crunchy sharpening, smeared texture, red/black posterization, unexpected dark specks from cleanup, or a face that is still unreadable compared with the intended final.

## Prompt Template For AI Reference

Use this structure and adapt to the frame:

```text
Use case: identity-preserve
Asset type: visual reference for camera-derived manual edit
Primary request: turn this camera photo into an award-winning [candid/group/profile/portrait] photograph while preserving the exact people, pose, expression, setting, crop, and real moment.
Style/medium: realistic high-end documentary/editorial photography, not AI-looking.
Composition/framing: preserve the composition unless a crop is explicitly requested; make the subject/focal moment feel intentional.
Lighting/mood: [specific lighting target], recover readable faces, preserve mood, control color cast, add subject separation.
Color palette: refined cinematic palette; natural skin tones; controlled shadows and highlights.
Retouching: natural cleanup only; preserve real skin texture and candid authenticity.
Constraints: preserve identity, expression, pose, hands, clothing, room, and real context.
Avoid: changed faces, plastic skin, fake bokeh, warped hands, changed expression, added/removed people, text, watermark.
```

## Local Edit Guidance

Use the actual photographic editing applications as the primary artistic surface:

- Use Lightroom or Camera Raw for source development, camera/lens correction, white balance, tone, color, noise control, and semantic local masks.
- Use Photoshop for layered local retouching, healing and cloning from real pixels, dodge and burn, texture-preserving skin work, precise color shaping, distraction control, compositing, and output sharpening.
- Use Computer Use or another available app-control capability to operate the installed applications directly. Keep Codex responsible for visual decisions and application interaction.
- Use `magick` or similar scripted tools only for contact sheets, format normalization, metadata checks, comparison strips, QA crops, delivery copies, and deterministic support operations. Do not use coarse scripted masks, broad colorize, CLAHE, or repeated filter stacks as the primary route to the artistic final.
- Keep intermediate files in `output/photo_edits/<folder>/<image-id>/` and retain a layered master whenever the application supports it.
- Avoid repeated JPEG decode/export cycles. Preserve the source untouched and export the delivery JPEG once from the accepted master.

For low-light party frames, typical manual targets:

- Lift face midtones selectively.
- Reduce excessive orange saturation while preserving tungsten warmth.
- Deepen background shadows and suppress clutter.
- Preserve phone/candle practical-light glow.
- Add selective sharpening to face, hair, jewelry, hands, and focal object.
- Use restrained noise reduction; do not smear texture.

### Low-Light Party Lessons

Read `references/low-light-party-lessons.md` before selecting or editing low-light party, phone-lit, candle-lit, or strongly tungsten-lit frames.

## Provenance Rules

- Keep AI references outside the camera-derived pixel pipeline.
- Treat AI-powered selection, masking, denoising, or analytic assistance as distinct from generative pixel replacement.
- Label any output containing generated or reconstructed regions as AI-assisted, even when the original canvas dimensions and most original pixels are preserved.
- Keep the original full-resolution camera image as the AI-assisted canvas whenever practical. Document reconstructed regions and inspect their boundaries, texture, grain, color, and identity at 100%.
- Do not remove or conceal provenance metadata or model watermarks to make an AI-assisted result appear camera-derived.
- Preserve original EXIF where practical and retain the untouched source file.

## Documentation After Each Image

Write `recipe.md` in that image's output folder with:

- source path
- AI reference path
- status: `camera-editable`, `ai-assisted-retouch-needed`, or `reject`
- final path, only when a final actually passes visual QA
- why the frame was selected
- whether the original had enough real detail to support the target
- AI reference target summary
- AI-vs-original editable and non-editable gaps
- manual edit decisions
- rejected iterations or mistakes
- resolution verification
- visual QA performed, including full-frame and detail-crop checks
- lessons to apply to the next image

Also update the folder-level `selection-manifest.md` after each image. The manifest is the queue-control document: it must show which files are finished, which are still pending, which were rejected, and which strong-but-not-camera-editable frames require AI-assisted retouching instead of pure camera-derived finishing.

## Required References

Read the following files when executing the corresponding part of the workflow:

- `references/end-to-end-workflow.md` - Detailed Codex-owned operating procedure from inventory through delivery.
- `references/visual-qa-and-acceptance.md` - Equal-size reference comparison, full-resolution crop inspection, artifact gates, and acceptance rules.
- `references/documentation-schema.md` - Required folder layout, manifest fields, per-image recipe fields, and status transitions.
- `references/low-light-party-lessons.md` - Detailed selection, lighting, skin, blur, and artifact lessons from prior low-light failures.
