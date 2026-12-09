---
name: anki-create
description: Create high-quality Anki flashcards from notes, documents, images, audio, or video. Use when the user asks to create, structure, or improve Anki cards or decks from source material.
---

# Create Anki Flashcards

## Workflow

1. Review the complete source and identify the learning objectives.
2. Organize cards from foundational recall to understanding and application.
3. Create atomic cards that test one fact, concept, or decision at a time.
4. Add varied examples and explicit contrast cards for easily confused concepts.
5. Use images, screenshots, audio, or interactive Anki features only when they improve recall or understanding. For video sources, select the exact frame that supports the tested concept.
6. Check the finished deck against the source and add any missing important material.

## Card Rules

- Keep prompts unambiguous and answers concise.
- Split overloaded cards instead of listing several independent facts.
- Preserve essential context so each prompt has one intended answer.
- Avoid duplicate cards and trivia that does not support the learning objectives.
- Prefer active recall; use cloze deletion only when context is necessary.
- Verify factual accuracy and source coverage before delivering the deck.

## Vocabulary-Only Lesson PDFs

When the user asks for vocabulary cards from a lesson worksheet or similar PDF:

1. Render and visually inspect the PDF, then identify the exact lesson title and the complete vocabulary section. Treat exercises, instructions, answer keys, grammar notes, and other sections as source content only when the user explicitly asks for them.
2. Name the lesson subdeck from the document title and place it under the requested parent deck: `<parent deck>::<document lesson title>`.
3. Create exactly one note for each vocabulary row. Default to German on the front and concise English on the back unless the user specifies another direction.
4. Normalize noisy dictionary exports instead of copying them verbatim:
   - remove repeated words, repeated plural forms, and duplicated translations;
   - use the German lemma as the prompt;
   - preserve the nominative article for every noun (`der`, `die`, or `das`);
   - preserve a plural-only noun as plural, but omit ordinary plural forms unless the user asks to study them;
   - preserve reflexive markers and multiword expressions such as `sich vorstellen` or `verheiratet sein`;
   - keep the English answer short, while retaining materially distinct meanings explicitly present in the source.
5. Do not silently add vocabulary from exercises or from outside knowledge. If correcting an obvious source export error, keep the correction conservative and traceable to the reviewed source.
6. Use stable note IDs, a dedicated one-card note type, and lesson/category tags so reruns update existing notes instead of creating duplicates.
7. Before reporting completion, verify the source-row count, unique prompt count, deck name, note fields, tags, note type, card template, and live Anki note count.
