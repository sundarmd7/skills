# Low-Light Party And Candid Lessons

Read this reference before selecting or editing phone-lit, candle-lit, club, restaurant, indoor party, or strongly tungsten-lit frames.

## Selection

- Inspect every important face at crop level before selecting a group candid. Strong group energy does not compensate for two or more unreadable faces on the pure camera-derived track.
- Inspect eyes before accepting a direct portrait. A pleasant full-frame lift cannot compensate for missing eye, skin, or hair detail.
- Inspect secondary anchors such as a glass, can, hand, phone, jewelry, or instrument. Do not let a readable smile hide failed eyes or focal-object detail.
- Treat motion blur as missing information. Sharpening and microcontrast cannot recover a face that the camera did not resolve.
- Prefer the technically strongest duplicate when several frames capture the same moment.

## Base Development

- Establish white balance and a clean exposure/tone-curve base before local masks.
- Avoid lifting orange shadows directly until skin behavior has been checked. This can produce muddy red skin or a foggy wash.
- Preserve tungsten ambience. Do not neutralize an orange room into a colorless room.
- Keep the room alive. Reject edits that crush the background simply to make faces brighter.
- Use restrained noise reduction. Preserve coherent grain and real texture.

## Local Lighting

- Treat phone-lit faces separately from other faces. Do not apply one face-lift mask to every person.
- Preserve practical-light direction and color. Do not cool or brighten phone spill until it resembles white paint.
- When phone spill looks painted, gently reduce the entire lit region instead of trying to neutralize tiny patches.
- Lift face midtones selectively while protecting forehead, cheek, tooth, and jewelry highlights.
- Apply earring, tooth, and smile adjustments narrowly. Broad brightening creates pasted-on blobs.

## Skin And Detail

- Keep believable pores and low-light texture. Avoid broad smoothing or negative clarity across an entire face.
- Use low-opacity dodge and burn to even low-frequency skin tone before reducing texture contrast.
- Check forehead and cheek highlights for white mask residue after every face-lift pass.
- Improve real exposure, color, noise, and edge separation. Do not fabricate face texture to imitate model-invented sharpness.

## Known Failure Modes

- Broad colored-speck removal can create dark artifacts. Remove only clearly distracting specks and inspect the actual final.
- Broad colorize passes can create orange or brown retouch haze.
- Aggressive CLAHE and high local contrast can create shirt bands, face halos, and crunchy texture.
- Wavelet or edge-map denoise can create severe noise-map artifacts.
- Automatic shadow lifting can make the frame foggy.
- Dense warm contrast can posterize skin into red and black.
- A full-frame preview can hide white face blobs, mask seams, and painted highlights.

## Iteration And Reclassification

- Compare the strict AI reference and camera-derived candidate at equal display dimensions before acceptance.
- Target one to three editable gaps in each pass.
- Allow one restrained refinement pass when the remaining gap is exposure, contrast, separation, warmth, or minor real eye/smile clarity.
- Reject the pass when it changes identity, invents texture, crushes shadows, or creates artifacts.
- Stop the pure track when conservative edits remain too blurred and sharpening produces red, crunchy, or smeared faces.
- Reclassify to `ai-assisted-retouch-needed` when the reference wins because it rebuilt eyes, faces, hair, hands, or focal objects.

## Completion Audit

- Inspect the actual exported final at full-frame and crop level.
- Create display-sized crops when a raw 100% crop is too magnified to judge the whole face.
- Demote a previously accepted final immediately when a completion audit or user review reveals face artifacts.
- Preserve the rejected version for audit, repair from the cleanest valid master, and update the recipe and manifest before continuing.
