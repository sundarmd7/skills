---
name: presentation
description: Create or revise presentation decks. Use when the user asks for slides, a slide deck, keynote or conference talk deck, presentation narrative, PPTX or HTML slides, minimalist slide design, or slide-by-slide story flow.
---

# Presentation

This is the single deck-creation skill in this skills repo.
Use it for story, slide sequence, information density, diagrams, and slide-level quality.
If the deck must follow a brand system, pair it with the relevant theme skill such as `helmholtz-ai-theme/`.

## Audience Default

- Assume a highly sophisticated technical audience unless the user says otherwise.
- Assume the audience is impatient, detail-oriented, and unforgiving of vague framing.
- Communicate directly.
  Talk about the system, the implementation, the evidence, and the trade-offs.
  Do not talk about what the deck is trying to do.
- For technical interviews, RFPs, consulting proposals, and architecture reviews, assume the audience is evaluating execution credibility.
  Optimize for trust, scanability, and due diligence before expressiveness.

## Deck Type

- Decide which artifact you are building before designing slides.
- `Live talk deck`:
  sparse slides, large type, one dominant visual, details carried in speech.
- `Decision artifact`:
  still minimal, but can use structured tables, exact categories, and denser evidence because the audience may read the deck directly.
- `Hybrid deck`:
  macro view on-slide, detailed view in appendix, zoom slide, or linked artifact.
- Bias toward `decision artifact` for sophisticated technical audiences unless the user explicitly wants keynote-style delivery.

## Workflow

1. Define the communication goal.
   Clarify the audience, the decision or impression the deck must create, and the delivery format.
2. Build the story before building slides.
   Write the sequence first. Give each slide one takeaway and make sure the order tells a coherent story.
3. Reduce to the minimum.
   Keep only the title, optional subtitle, and the visual or evidence needed to support the spoken explanation.
4. Prefer one strong visual.
   One diagram and one title is the default pattern whenever possible.
5. Verify every slide individually.
   Check fit, readability, balance, and whether the slide earns its place in the narrative.
6. Score confidence honestly.
   After rendering, assign a confidence score from `0-100` for story quality, visual consistency, brand fidelity, fit, and readability.
   If confidence is below `98`, do not finalize. Rethink the slide sequence, revise the visuals, rerender, and repeat until confidence is at least `98`.

## Layout Anchoring

- Pin all content to the top of the slide.
  Use `justify-content: flex-start` or the equivalent in the slide framework so that the title always appears at the same vertical position regardless of how much content follows it.
  Marp and similar CSS-based slide tools default to vertical centering, which causes the title to drift up or down depending on diagram height or table row count.
  Override this default.
- The title position must be identical on every content slide.
  If titles appear to shift between slides when flipping through the deck, the layout is broken.
  Fix the anchoring, do not adjust content to compensate.

## Visual Consistency

- Use a single rendering style for all slide content.
  If diagrams use a hand-drawn or sketch aesthetic, tables, cards, and other structured content must use the same aesthetic.
  Do not mix CSS-rendered HTML tables with sketch-mode D2 diagrams in the same deck.
- When using D2 sketch mode for architecture diagrams, also use D2 sketch mode for tables, grids, and metric cards.
  D2 grid layouts (`grid-rows`, `grid-columns`) can represent tabular data in the same visual language as flow diagrams.
- In D2 table diagrams, use exactly two fill colors: one for the header row and one for all data rows.
  The header row gets the accent fill (e.g. `#CDEEFB`).
  Every data row gets the same neutral fill (e.g. `#FFFFFF`).
  Do not vary data-row colors to signal importance, grouping, or the last row.
  Color variation in data rows creates visual noise and breaks the clean table structure.
- Every content slide should follow the same structural pattern: brand logo, title, one visual.
  This eliminates layout variation and makes the deck feel controlled.

## Underlying Principles

- Structure can replace prose.
  Tables, columns, headers, timelines, and grouped labels can carry meaning without full sentences.
- Sequence should mirror evaluation logic.
  Order slides the way a serious reviewer will interrogate the work:
  what it is, how it works, what it depends on, how it is staffed, what it costs, what can fail.
- Evidence beats explanation.
  Prefer showing the architecture, phases, risks, commands, or numbers over describing them abstractly.
- Exactness comes before visualization.
  When precision matters, the table or exact figure is primary and the chart is secondary.
- Consistency builds trust.
  Repeated layout, typography, spacing, and logo placement create the feeling of control.
- Branding should stay subordinate.
  Brand marks and theme should signal professionalism without competing with the content.
- Macro diagrams are valid.
  A dense architecture diagram may exist to prove system coverage, not to make every label readable from the back of the room.
  If using that pattern, pair it with a zoom, appendix, or linked high-resolution version.

## Non-Negotiables

- Do not add meta information about the slide itself.
  Avoid labels such as "what this slide shows", "design intent", "validation section", or other presenter-facing framing.
- Do not add meta information about the presentation itself.
  Avoid phrases such as "this submission is designed to", "the goal was to", "reviewer takeaway", "the review path", or other statements about intent, persuasion, or packaging.
- Do not use slides as speaker notes.
  Spoken narration should carry the detail; the slide should support it.
- Do not fill slides with prose.
- Do not place a diagram on a slide unless it fits comfortably and remains readable.
- Do not keep fluff because it is technically correct.
  If it does not help the story, remove it.
- Show, do not tell.
  Prefer direct evidence of the work over claims about the quality of the work.
- Do not confuse “minimal” with “empty.”
  A slide may contain a table or dense evidence surface if the structure makes it scannable and the audience needs the precision.

## Story Construction

- Build the deck as a sequence, not as isolated slides.
- Start with a clear story spine.
  A common pattern is: problem -> approach -> structure -> proof -> outcome.
- Make sure each slide answers the question raised by the previous slide.
- Keep one idea per slide.
  If two ideas compete, split the slide.
- Put assumptions and trade-offs where they matter in the work, not in a detached meta slide.
- Lead with what was built and how it behaves.
  If a slide can be rewritten from intent-language into work-language, rewrite it.
- For decision artifacts, make each slide answer one evaluator question.
  Examples:
  "What is the architecture?"
  "What are the phases?"
  "What are the risks?"
  "What is the staffing model?"
  "What is the budget?"

## Title Slide

- The title slide must contain exactly two elements: the presentation title and the author name.
- The author is always **Sundar Das** unless the user explicitly overrides it.
- Do not add subtitles, taglines, claims, dates, or any other text to the title slide.
- The title slide exists to name the work and identify the author. Nothing else.

## Slide Rules

- Prefer assertion-style titles when the slide is explanatory.
  State the point of the slide, not the topic.
- Precise structural titles are acceptable for decision artifacts.
  If the slide is mainly a timeline, risk table, staffing table, or budget table, a topic title can be correct if the content itself carries the evidence.
- Titles must describe the work, not the presentation.
  Good: "Helm made the deployment a single source of truth."
  Good: "Project budget breakdown."
  Good: "Risks and mitigation strategies."
  Bad: "The review path is short."
  Bad: "Why this matters."
  Bad: "How we approached the problem."
- Keep text to the absolute minimum.
  Fewer words is better. If the slide still works after removing text, remove it.
- Prefer phrases, fields, and categories over sentences when the layout already provides the grammar.
  Good: `Risk | Mitigation`
  Good: `Category | Cost | Percentage`
  Bad: long explanatory paragraph under a table that already makes the point.
- Prefer zero bullets.
  If bullets are necessary, keep them very short and use at most three.
- Prefer one diagram and one title whenever possible.
- Tables are allowed when the table is the clearest evidence surface.
  Use them for phases, risks, staffing, tools, costs, and other structured comparisons.
- Keep generous whitespace.
- Use large, readable type.
- Use high contrast and strong alignment.
- If a diagram is dense, simplify it or split it across slides.
- Use direct labels in diagrams and charts instead of legends when possible.

## Fit And Readability Checks

- Every title must fit on a single line at presentation scale.
  If a title wraps, shorten it until it fits.
  An orphaned word or short fragment on a second line signals the author did not check the output.
  Never solve title overflow by reducing font size; shorten the wording instead.
- Set readability floors before laying out content.
  Start around `36-44 pt` for titles and `24-28 pt` for body text.
  Treat `18 pt` as an absolute floor, not a target.
- Cap slide density.
  Prefer zero bullets.
  If bullets are necessary, keep them very short and use at most three.
  Avoid text blocks longer than roughly six lines.
- Keep content inside a safe area.
  Leave generous inner margins and keep critical text and diagram labels away from edges and the bottom of the slide.
- Prefer placeholders and stable layouts over ad hoc floating text boxes.
  Use slide layouts that preserve alignment and make overflow easier to detect.
- Do not solve overflow by shrinking text below the readability floor.
  Split the slide, simplify the visual, or move detail into speech or an appendix slide.
- Keep contrast high.
  Use at least `4.5:1` contrast for normal text and avoid placing text over busy or patterned backgrounds.
- Apply the same rule to diagrams.
  If labels become tiny, crowded, or touch the edge of the content area, the diagram is too dense for one slide.

## Diagram Guidance

- For technical decks, use **D2 exclusively for all content-slide visuals** unless the user explicitly asks for a different visual system.
  That includes architecture diagrams, process flows, tables, grids, cards, scoreboards, trade-off matrices, and metric summaries.
- Do not mix HTML/CSS-rendered tables or cards with D2 visuals in the same deck.
  Once D2 is chosen, D2 is the entire content-surface language.
- Render the diagram and check the actual slide output, not just the source.
- Scale diagrams to fit the available content area precisely.
- If the diagram feels cramped, it is too dense for the slide.
- Keep diagram labels at body-text readability, not as microtext.
- Favor simpler node wording and fewer connections over shrinking the whole diagram.
- If the purpose of the diagram is macro system coverage rather than live readability of every component, say so through the slide design.
  Keep the slide clean, show the overall architecture, and provide a zoom path elsewhere if needed.

## Confidence Gate

Before declaring a deck done, explicitly answer:

- `Story confidence:` does the sequence survive hostile reviewer scrutiny?
- `Visual confidence:` does every content slide use one consistent visual language?
- `Render confidence:` were the rendered outputs actually inspected, slide by slide?
- `Brand confidence:` does the result follow the chosen brand system without improvisation?
- `Fit confidence:` do all titles, labels, and visuals fit cleanly at presentation scale?

If the honest overall confidence is below `98`, stop, rethink, revise, rerender, and re-check. Do not finalize a `90-97` deck as “good enough.”

## Quality Check

Before presenting a final deck, confirm all of the following:

- Every title, subtitle, eyebrow, caption, and label passes the same test:
  it describes the work itself, not the deck, the presenter, the submission, the audience, or the review process.
- Run a final meta-language pass over the exact rendered text.
  Delete or rewrite anything that sounds like persuasion, intent, framing, or packaging.
- Treat section labels and eyebrows as guilty by default.
  If they do not carry real technical content, remove them.
- Confirm the deck type is correct.
  If the audience needs a decision artifact, do not force everything into keynote-style slides.
- The story flow makes sense slide to slide.
- The slide order mirrors how a serious reviewer would evaluate the work.
- Each slide contains only the minimum text needed.
- No slide contains meta commentary about what it is trying to do.
- No slide contains intent-language about the deck, the submission, the presenter, or the reviewer.
- Each slide is built around one point only.
- Every dense slide earns its density.
  If a table or complex diagram exists, it is because the audience needs exact structure or complete system coverage.
- Each diagram fits fully inside the slide and remains readable at presentation scale.
- No diagram is cropped, overflowing, or visually cramped.
- The slides are sparse, legible, and aesthetically consistent.
- Every slide supports spoken explanation instead of duplicating it.
- The slide has been checked in actual presentation output, not only in the editor.
- The rendered output has been reviewed slide by slide after the final render pass.
- A confidence score was assigned after render review, and it is at least `98`.
- Nothing important sits near the slide edge or bottom cutoff zone.
- No text was reduced below the readability floor just to make it fit.
- Every claim on a slide is visible in the code, config, tests, commands, or diagrams.
- Highly sophisticated technical audiences should see implementation and evidence first.
  If a phrase could be removed without changing the technical substance, remove it.
- Consistency is visible.
  The deck uses repeated spacing, title treatment, grid logic, and branding placement instead of slide-to-slide novelty.
