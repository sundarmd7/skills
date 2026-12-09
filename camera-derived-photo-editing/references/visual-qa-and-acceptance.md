# Visual QA And Acceptance

## Core Rule

Treat visual inspection of the actual exported file as the authority. Metadata, dimensions, successful commands, saved application documents, and attractive thumbnails are necessary evidence but never sufficient evidence.

Codex must perform every QA step directly. Do not ask the user to inspect routine intermediate files or decide whether obvious artifacts are acceptable.

## Required Comparison Views

Create and inspect both comparison classes.

### Aesthetic Comparison

Downsample the camera-derived final to the strict AI reference's display dimensions. Compare side by side at the same scale.

Judge:

- subject emphasis and emotional clarity
- overall lighting and atmosphere
- skin tone and facial readability
- palette and white balance
- subject/background separation
- distraction control
- naturalness and photographic coherence

Do not upscale the AI reference and treat invented micro-detail as ground truth.

### Fidelity Comparison

Inspect the full-resolution camera-derived final at 100%. Create display-sized crops from the actual final export for every important failure point.

Inspect:

- every important face and both eyes where visible
- skin and forehead highlights
- teeth, lips, beard, and hair edges
- hands, jewelry, instruments, drinks, phones, and focal objects
- clothing texture and high-contrast edges
- practical lights and bright reflections
- retouched blemishes and cloned regions
- subject/background mask boundaries

## Mandatory QA Assets

Save:

- strict AI reference versus final at equal display dimensions
- original versus final at equal display dimensions
- final full-frame preview
- one crop per important face
- crops for hands or focal objects when they materially affect the image
- metadata report containing source and final dimensions, aspect ratio, color space, and file type

Use filenames that include the source ID, accepted version, region, and `final` or `rejected` status.

## Immediate Failure Conditions

Fail the candidate when any important area contains:

- white blobs or painted highlights
- plastic or poreless skin
- smeared texture
- mask seams or halos
- crunchy sharpening or ringing
- red/black posterization
- color banding introduced by the edit
- cloned repetition or broken facial texture
- inconsistent eye, tooth, beard, or hair detail
- warped anatomy or changed identity
- unexpected dark specks from cleanup
- crushed room atmosphere
- uncontrolled phone, candle, lamp, or flash highlights
- an AI reference that remains clearly superior on editable qualities

Demote a previously accepted final immediately when later inspection or user review reveals one of these failures. Preserve the rejected file for audit, return to the cleanest valid master, and update both recipe and manifest.

## Acceptance Matrix

Score each item as `pass`, `needs-work`, or `not-camera-editable`:

| Area | Acceptance condition |
| --- | --- |
| Moment | Subject and emotion are immediately legible |
| Tone | Faces are readable and highlights/shadows remain photographic |
| Color | Skin is believable and the palette feels intentional |
| Separation | Attention lands on the intended subject without fake depth |
| Retouch | Cleanup is invisible at normal size and 100% |
| Texture | Skin, hair, clothing, and grain remain coherent |
| Identity | People, pose, expression, and anatomy remain faithful |
| Reference gap | Final meets or exceeds the strict reference on every editable quality |
| Resolution | Required dimensions and aspect ratio are preserved |
| Provenance | Output is delivered in the correct camera-derived or AI-assisted track |

For AI-assisted outputs, also inspect generated-region boundaries, identity continuity, grain matching, color matching, and preservation of the original full-resolution canvas whenever technically possible.

Accept only when all critical areas pass. Do not average a failed face or identity check into an otherwise attractive image.

When an item is `not-camera-editable`, decide whether the image can still be excellent without that model-invented improvement. If not, reclassify it to `ai-assisted-retouch-needed` or `reject`.

## Final Verification Record

Record in `recipe.md`:

- exact final path and accepted version
- comparison and crop paths inspected
- visible gaps remaining, if any
- reasons the final matches or beats the reference on editable qualities
- source and final dimensions and color profiles
- camera-derived or AI-assisted provenance class
- reviewer identity as `Codex visual inspection`
- timestamp of final inspection
