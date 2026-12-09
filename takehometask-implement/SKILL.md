---
name: takehometask-implement
description: This skill should be used when the user asks to "implement this engineering task", "build the solution", "execute the plan", "start coding", "implement from the plan", or is ready to implement after an approved PLAN.md has been produced by takehometask-plan. This is the IMPLEMENTATION HALF of the two-skill engineering workflow. Requires PLAN.md to exist and be approved before starting.
---

# Engineering Task Implementer

Execute an approved plan to deliver a production-quality, fully verified submission at the standard of a staff engineer who assumes complete ownership of correctness, quality, and consequences.

**The standard: every requirement met, every edge case handled, every test passing, every design decision traceable, every claim in the README verifiable by running the exact commands written there.**

**Hard rule: do not write a single line of implementation code before PLAN.md has been read in full and its Behavioral Compliance Map has been restated.**

---

## Execution Model

Two sequential phases. Each phase gate must be completed before the next starts.

At every gate, assign an explicit confidence score from `0-100`.
If confidence is below `98`, do not proceed. Re-open planning, rethink the design, or re-implement the weak area until confidence is at least `98`.

```
Phase 3: IMPLEMENT  →  Ingest PLAN.md → build all components → mid-point verification → complete
Phase 4: VERIFY     →  Tests + audits + red-team + competitive assessment → Phase 4 Artifact
                              ↓
                        Submission complete
```

---

## Phase 3: IMPLEMENT

### 3.0 Ingest PLAN.md — First Act, No Exceptions

Before writing any code, any configuration, any test, any documentation:

1. Read `PLAN.md` completely from start to finish
2. Print a summary paragraph: what is being built, what it must do, what constraints are absolute
3. Restate the **Behavioral Compliance Map** verbatim — every row, every expected output
4. Restate every **Absolute constraint** from the requirements list
5. Declare: "Implementation will not proceed in a direction that contradicts any row in this map or any absolute constraint"

If `PLAN.md` does not exist:
```
PLAN.md not found.
Run takehometask-plan and have the plan reviewed before implementing.
Do not proceed.
```

If any Behavioral Specification row is ambiguous or any constraint is unclear: state the ambiguity, reason through it to a resolution, record the resolution, and proceed only when resolved. An unresolved ambiguity going into implementation guarantees a defect.

### 3.1 Implementation Order

Build in this sequence. Do not skip steps or reorder:

1. **Data models and core interfaces** — the contracts that all other code depends on
2. **Core domain logic** — pure functions and business rules with no I/O
3. **Side-effect implementations** — the default (production) implementations of injectable interfaces
4. **Infrastructure and integration layer** — I/O, config loading, external adapters
5. **Orchestration and entrypoint** — CLI, API handler, workflow runner
6. **Tests** — unit first, then integration, then acceptance against Behavioral Compliance Map
7. **Documentation** — README, design notes, inline docs
8. **Packaging** — task runner, dependency manifest, environment config, CI config

This order ensures the most important contracts exist before any code depends on them, and that tests can be written against a stable interface.

### 3.2 Per-Component Discipline

After completing each component:

- Does every public function/method have a clear contract (inputs, outputs, errors)?
- Does this component handle its error cases explicitly, with specific diagnostic messages?
- Is every side effect injectable rather than hardcoded?
- Does this component have at least one test that would fail if its core logic were broken?
- Is the code readable to a reviewer who was not present when it was written?

If any answer is no: fix it before moving to the next component.

### 3.3 Mid-Implementation Behavioral Check — Mandatory

After completing core domain logic (step 2) and before building infrastructure:

1. Re-read the Behavioral Compliance Map from PLAN.md
2. For every row: trace through the just-written code and confirm it would produce the stated output
3. For every Absolute constraint: confirm the implementation does not violate it
4. Assign a confidence score for the current implementation direction

If any row fails: fix the core logic now. Do not proceed with a known defect and plan to fix it later. Defects deferred to later are defects that ship.
If confidence is below `98`, stop and rethink the design now rather than layering more code on an uncertain foundation.

### 3.4 Engineering Principles — Non-Negotiable

These are not suggestions. Each one must be satisfied before Phase 4.

**Dependency injection for all side effects.** Console output, file I/O, network calls, time, randomness — all must be injectable. Define a minimal protocol or interface with a real default implementation. Tests inject a recording implementation. Never rely on patching globals or capturing stdout when a clean seam is feasible.

**Input validation at every trust boundary.** Where external data enters — CLI args, message payloads, config files, API inputs — validate types, required fields, value ranges, and structural constraints before processing. Raise specific, actionable errors that name the field, the problem, and what was expected.

**State lifecycle management.** Every resource acquired is released. Every entry added to a stateful store is removed when its purpose is complete. Unbounded accumulation is a production defect regardless of current scale.

**Fail fast with diagnostic errors.** Silent failures and generic exceptions are unacceptable. Error messages must identify what failed, what was expected, and what was received. A future engineer debugging this system must be able to understand any error without reading the source code.

**Contract preservation for locked interfaces.** For every interface the task declares must not change: after writing the file, run an actual diff or structural comparison against the original. A difference in a locked interface is a constraint violation, not a style choice. Fix it immediately.

**Single responsibility and clean boundaries.** Each module has one reason to change. Business logic does not import I/O. Configuration loading does not mix with computation. Tests do not depend on implementation details.

**Configuration hygiene.** Secrets never appear in source code or committed files. Every required environment variable is documented in `.env.example`. Schema validation is applied to configuration files where the ecosystem supports it.

**Production completeness.** Resource limits, security contexts, health probes, and structured logging are not deferred to "later." They exist as correct stubs from the first commit.

### 3.5 Post-Implementation Audit — Before Phase 4

After all components are written, before running any tests:

**Requirements audit:** Re-read every requirement from PLAN.md. For each one: is it satisfied? If any is marked N/A, is the reason valid?

**Behavioral Compliance audit:** Re-read every row of the Behavioral Compliance Map. For each row: trace through the code or run it and confirm the output matches exactly.

**Absolute constraint audit:** For every locked interface, diff the original against the implementation. Zero deviation permitted.

**Engineering Principles audit:** For every principle in the checklist: is it actually satisfied, or just present in spirit? Each one must be concretely verifiable.

**Documentation audit:** Does the README contain: what the project does, prerequisites, exact install commands, exact run commands, exact test commands, design decisions with rationale? Can a reviewer follow it from a clean machine without prior knowledge?

Assign a post-implementation confidence score.
If confidence is below `98`, do not enter Phase 4 yet. Re-open implementation and, if needed, re-open PLAN.md assumptions until confidence is at least `98`.

Fix every gap found here. Phase 4 is for verification, not for catching things that should have been fixed in Phase 3.

---

## Phase 4: VERIFY

Phase 4 is not a formality. It is adversarial. The goal is to find every flaw before a reviewer does.

### 4.1 Execute All Tests

Run the full test suite from a clean state. Use whatever test runner the project declares.

Run all validation tools the project declares: schema validators, linters, formatters, infrastructure validators.

All tests must pass. All validators must pass. Fix any failures before continuing. Do not proceed to 4.2 with a red test suite.

Record the result: number of tests, pass/fail, validation results.

### 4.2 Clean-Room Verification

Simulate exactly what a reviewer does when they receive the submission:

1. Start from a clean directory (or `git clean -fdx`)
2. Follow the README prerequisites section — install exactly what is listed, nothing more
3. Run every command in the README exactly as written
4. Verify each command succeeds with no undeclared dependencies, no hardcoded paths, no environment assumptions

If any step fails: fix the README or the code, then repeat from step 1. Clean-room failures are submission failures.

### 4.3 Behavioral Compliance Audit

For every row in the Behavioral Compliance Map:

| Spec ID | Input | Expected Output | Actual Output | Status |
|---------|-------|----------------|---------------|--------|
| B1 | ... | ... | ... | ✅ / ❌ |

Run or trace every row. Produce actual output, not assumed output. Every ❌ is a defect that must be fixed before declaring done.

### 4.4 Requirements Compliance Audit

For every requirement extracted in Phase 0:

| # | Requirement | Classification | Status | Evidence |
|---|-------------|---------------|--------|----------|
| 1 | [quoted text] | Absolute / Directional / Implicit | ✅ / ❌ | how verified |

Every ❌ is a defect. Every Absolute constraint with a ❌ is a disqualifying defect.

### 4.5 Red-Team Review — Minimum 15 Rows

Simulate the specific reviewer modelled in PLAN.md. Be genuinely adversarial. For each item below, and for any domain-specific objections relevant to this task:

1. "technically did it, but not in a scalable or maintainable way"
2. "used the right framework but not convincingly — doesn't understand it"
3. "solved the happy path only — the first malformed input would crash it"
4. "removed duplication but missed the real abstraction"
5. "gave me code but not a runnable, reproducible submission"
6. "tests check that it runs, not that it works — I could break the logic and half would still pass"
7. "hardcoded where it should have injected"
8. "state accumulates forever — this is a memory leak in any real workload"
9. "broke a stated constraint and didn't notice"
10. "can't run the tests — a dependency isn't declared"
11. "applied generic clean-code patterns but doesn't understand this domain"
12. "error messages are useless — they don't tell me what went wrong"
13. "README instructions don't work on a clean machine"
14. "no evidence of research — just used whatever they already knew"
15. "this would fail in production on day one for reasons that are obvious to a domain expert"

For each row: does it apply to this submission? If yes, is it fixable? What was done?

**Every row where "Fixable: Yes" must be fixed before declaring done. No exceptions.**

### 4.6 Competitive Assessment — Minimum 5 Rows

List at least 5 things a stronger competing submission would have. Be honest. For each:
- Is it implemented? If yes, where?
- Is it intentionally omitted? If yes, give a genuine reason — not "ran out of time" or "out of scope" unless it truly is
- Is it genuinely out of scope?

Any feasible item that is not overengineering must be implemented.

### 4.7 Domain Signal Audit

Ask: does this submission demonstrate that the domain is understood, or does it look like a generalist applied clean-code patterns without domain knowledge?

- Are the patterns used recognisable to a domain expert as correct choices?
- Are the libraries and tools the ones a domain practitioner would choose?
- Does the test strategy match the domain's testing challenges?
- Does the documentation use domain-appropriate language and structure?

If any answer is no: identify the gap and fix it.

### 4.8 Final Confidence Gate

After all Phase 4 checks are complete, assign one final confidence score for the submission.
This score must reflect whether you would stake the submission on adversarial review by a strong domain expert.
If confidence is below `98`, do not declare completion. Return to the relevant phase, rethink weak assumptions, replan if necessary, and rerun verification.

### Phase 4 Gate — Print Phase 4 Artifact

```
## Phase 4 Artifact

### Test Results
Tests: [X passed, Y failed]
Validation: [result of all validators]

### Clean-Room Result
[pass / fail — describe what was verified]

### Behavioral Compliance Audit
[full table — every spec row with actual output and status]

### Requirements Compliance Audit
[full table — every requirement with status and evidence]

### Red-Team Table
[15+ rows — objection, applies, fixable, action taken]

### Competitive Assessment
[5+ rows — item, status, reason if omitted]

### Domain Signal
[assessment of whether the submission demonstrates domain understanding]

### Final Confidence
[score/100 with concise justification]

### Open Items
[any items that could not be fixed, with honest explanation]
```

**The submission is not complete until this artifact is printed, every fixable item in the red-team table has been resolved, and the final confidence score is at least `98`.**

---

## The Standard

A complete submission:
- Passes every Behavioral Compliance row with exact expected output
- Satisfies every requirement, with absolute constraints holding without exception
- Runs from the README without any undeclared preconditions
- Handles malformed input with specific, actionable errors
- Manages all acquired resources and state to completion
- Has tests that would catch a regression in any core behaviour
- Demonstrates to a domain expert that the domain is understood

That is the bar. Anything below it is not done.
