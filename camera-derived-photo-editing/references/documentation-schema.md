# Photo Workflow Documentation Schema

## Collection Layout

Use this logical structure:

```text
<source collection>/
  <camera files>
  final output/
  ai reference/
  ai assisted output/

output/photo_edits/<collection>/
  WORKFLOW.md
  selection-manifest.md
  <source-id>/
    recipe.md
    work/
    qa/
    <layered-master>.psd or <layered-master>.tif
    <strict-ai-reference>.png
    <creative-ai-reference>.png
    <accepted-final>.jpg
```

Keep source files untouched. Keep working and QA artifacts outside delivery folders.

## WORKFLOW.md Required Fields

Record:

- collection name and source folder
- Codex as end-to-end operator
- available source formats and important limitations
- installed primary editing applications
- working and delivery paths
- default provenance track
- whether AI-assisted reconstruction is authorized
- sequential one-image rule
- application and scripted-tool routing
- reference strategy
- visual QA requirements
- naming rules
- links to the active skill and manifest

## Selection Manifest Required Sections

Maintain:

1. Source inventory and delivery folders
2. Active workflow version
3. Queue order
4. `camera-editable`
5. `ai-assisted-retouch-needed`
6. `reject`
7. Finished camera-derived outputs
8. Finished AI-assisted outputs
9. Pending or blocked images
10. Superseded or demoted finals

For every image, record source ID, status, short selection reason, important technical limitation, final/reference paths when applicable, accepted version, and QA state.

Update the manifest after every status transition. Never rely on folder contents alone to infer state.

## Status Transitions

Allow:

```text
unreviewed -> camera-editable
unreviewed -> ai-assisted-retouch-needed
unreviewed -> reject
camera-editable -> editing
editing -> camera-derived-finished
editing -> ai-assisted-retouch-needed
editing -> reject
camera-derived-finished -> editing       # QA or user review found a defect
camera-derived-finished -> superseded
ai-assisted-retouch-needed -> ai-assisted-finished
ai-assisted-retouch-needed -> reject
```

Never transition to a finished state without documented visual QA of the actual exported file.

## Per-Image recipe.md Template

```markdown
# <source-id> recipe

## Source And Paths
- Original:
- Working master:
- Strict AI reference:
- Creative AI reference:
- Accepted final:
- Delivery copy:
- Rejected versions retained for audit:

## Status
- Classification:
- Provenance track:
- Current state:

## Selection Reason
- Artistic reason:
- Technical editability reason:
- Stronger duplicate check:

## Source Assessment
- Dimensions and format:
- Focus and motion:
- Highlight and shadow latitude:
- Important recoverable detail:
- Missing or non-recoverable detail:

## AI Art Direction
- Strict reference target:
- Creative-ceiling target:
- Identity or geometry drift observed:

## Regional Edit Map
| Region | Source state | Target | Tool or layer | Camera-editable? |
| --- | --- | --- | --- | --- |

## Lightroom Or Camera Raw Development
- Base profile and lens correction:
- White balance and tone:
- Noise and detail:
- Semantic masks and adjustments:

## Photoshop Retouch
- Heal and clone:
- Dodge and burn:
- Skin texture:
- Eyes, teeth, beard, hair, clothing, and focal objects:
- Background and distraction control:
- Color grade and sharpening:

## Iterations
- Accepted passes:
- Rejected passes and reasons:
- Remaining reference gaps:

## Resolution And Color Verification
- Original:
- Master:
- Final:

## Visual QA
- Equal-size strict-reference comparison:
- Original-versus-final comparison:
- Full-frame preview:
- Face and detail crops:
- Acceptance result:
- Inspected by: Codex visual inspection
- Inspection timestamp:

## Lessons
- Keep:
- Avoid:
- Prompt or workflow update for next image:
```

## AI Art-Direction Prompt Record

Save the exact prompt used for every accepted reference. Include:

- use case and provenance track
- identity and geometry constraints
- subject and emotional target
- lighting and palette target
- local retouch target
- texture requirements
- forbidden changes

Record model limitations or drift that should alter the next prompt.

## Filename Rules

Preserve the source ID at the beginning of every artifact name.

Recommended patterns:

```text
<id>-ai-reference-strict.png
<id>-ai-reference-creative.png
<id>-camera-derived-master-vNN.psd
<id>-camera-derived-final-vNN.jpg
<id>-ai-assisted-final-vNN.png
<id>-qa-ai-vs-final.jpg
<id>-qa-final-full.jpg
<id>-qa-final-<region>.jpg
```

Use stable delivery filenames only after acceptance. Keep versioned masters and rejected outputs in the working folder for audit.
