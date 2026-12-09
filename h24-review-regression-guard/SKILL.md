---
name: h24-review-regression-guard
description: Perform a strictly read-only H24 code review against the recurring issues recorded from backend MR !259, backend MR !271, frontend MR !378, and their pre-MR audits. Use before declaring an H24 branch or merge request review-ready, or when checking whether new code repeats prior reviewer feedback about overengineering, dependency injection, provider contracts, polling, retries, Pydantic models, type safety, migrations, scope hygiene, observability, rendering, frontend async behavior, tests, or CI coverage.
---

# H24 Review Regression Guard

Review a fixed diff against the complete historical issue catalog. Treat repeat findings as preventable regressions and report them before ordinary new findings.

## Non-negotiable boundary

Operate read-only.

- Do not edit, format, generate, move, or delete repository files.
- Do not stage, commit, push, rebase, merge, or amend.
- Do not reply to, resolve, or create merge-request discussions.
- Do not modify CI, tickets, browser state, services, databases, or environment files.
- Use only non-mutating inspection and test commands. If a test writes fixtures or generated files, do not run it without explicit user authorization.
- End after reporting. A separate explicit request is required for implementation.

## Required reference

Read [references/reviewer-issue-catalog.md](references/reviewer-issue-catalog.md) completely before reviewing code. It is the source of truth for repeat-offense checks and must be updated when new reviewer feedback is supplied.

## Review procedure

### 1. Pin the review surface

Record:

- repository and merge-request URL, if available;
- target/base ref and source/head ref;
- merge base and exact diff command;
- commit list;
- changed-file list and line-count breakdown by production code, tests, migrations, configuration, documentation, and discovery artifacts;
- relevant repository instructions, specifications, and architecture/context maps.
- the complete ordered catalog-ID list and its exact count.

Use a three-dot diff against the merge base. Do not review an unspecified or moving working-tree comparison as though it were the MR diff.

Read the governing specification before treating a missing mechanism as a defect. An explicitly excluded webhook, sweep, outbox, endpoint, retry layer, or UI flow is an accepted scope boundary unless the implemented behavior violates an in-scope requirement. Record material accepted risks separately; do not invent the excluded architecture during review.

### 2. Read current reviewer discussions

When an MR exists, retrieve every non-system discussion, including resolved threads. Preserve note IDs, file paths, line positions, authors, and resolution state. Count raw non-system notes, resolvable discussions, unresolved discussions, and consolidated root causes separately; never substitute one count for another. Compare current code with the exact concern; do not assume a resolved thread is irrelevant to regression detection.

### 3. Audit every catalog item

For every item in the catalog, record one result:

- `FAIL`: the diff repeats the issue;
- `PASS`: relevant code was inspected and does not repeat it;
- `N/A`: the diff cannot exhibit it;
- `UNCERTAIN`: evidence is insufficient and the exact missing evidence is named.

Never omit a catalog item merely because another item appears more severe. Group results in the report, but maintain complete coverage.

Before reporting, compare the number and ordered IDs in the coverage matrix with the catalog list captured in step 1. Do not finish while an ID is missing, duplicated, or out of order.

### 4. Trace behavior, not only syntax

For stateful or provider-backed code, trace at least:

1. input validation;
2. untrusted response validation;
3. state transitions and terminal states;
4. retry ownership, attempt budget, and timeout behavior;
5. persistence side effects and race checks;
6. user-visible result and error behavior;
7. frontend refresh or polling lifecycle;
8. tests and CI jobs that actually exercise the path.

Count concrete fetch, poll, parse, retry, and persistence sites. Flag different policies for the same operation.

### 5. Apply the simplicity test

For each changed function or class, ask:

- Does it have one clear owner and one reason to change?
- Are dependencies real domain collaborators, or test seams injected into production code?
- Do callbacks hide database, network, or lifecycle side effects?
- Is a new abstraction simpler than direct orchestration in the existing owner?
- Is the same response converted from typed model to dictionary and revalidated?
- Is handwritten validation duplicating Pydantic or an existing model?
- Are constants, statuses, and error policies named for their actual domain meaning?
- Did the diff add guardrails for a scenario that has not been observed or required?

Prefer deletion or inlining of accidental complexity over wrapping it in another protocol, class, registry, dataclass, or callback bundle.

### 6. Verify MR hygiene

Inspect every changed file for ticket relevance. Explicitly identify:

- discovery runners, experiments, generated evidence, research PDFs, or signed/provider payloads;
- unrelated deletions or drive-by refactors;
- configuration changes added only to support local research;
- migrations that can be one unreleased migration;
- obsolete files made irrelevant by the change;
- empty MR descriptions or missing deployment/configuration notes.

Large line counts must be explained by category. Do not equate passing CI with review readiness.

### 7. Verify tests and gates

Map each production behavior to a test and each test command to an actual CI job. Report when:

- unit tests exist but CI does not run them;
- linting or type checking is disabled, ignored, or absent;
- mocks validate only a locally invented contract rather than the live integration;
- React tests pass with `act(...)` warnings or unawaited async work;
- lifecycle tests stop below the worker/database boundary;
- a structural rewrite invalidates tests that have not been re-reviewed.

## Evidence rules

- Cite file paths and tight line ranges.
- Quote or paraphrase the historical catalog item being repeated.
- Explain the concrete consequence; do not report style preference as a defect.
- Distinguish hard defects, repeat-offense design problems, hygiene problems, and judgment calls.
- State when reviewer wording is partly inaccurate while preserving the valid underlying concern.
- Do not recommend unifying two constraints merely because their constants share a name; first prove they represent the same domain rule.
- Do not expose provider error text to users merely to improve logs. Preserve safe public errors and improve internal observability separately.

## Severity calibration

- `P0`: exploitable security issue, irreversible data loss, or production-wide outage.
- `P1`: user-visible correctness failure, data integrity failure, deployment blocker, or valid work made permanently unrecoverable.
- `P2`: maintainability, readability, type-safety, test-gate, MR-scope, or repeat-offense issue that should be corrected before merge but is not itself a current user-visible failure.
- `P3`: low-risk polish or optional cleanup.

Do not inflate every reviewer-requested change to `P1`. If a finding has both behavioral and maintainability consequences, state which concrete consequence determines its severity.

## Required report format

Lead with one verdict: `READY`, `NOT READY`, or `BLOCKED BY MISSING EVIDENCE`.

Then report:

1. **Repeat offenses** — catalog failures, highest severity first.
2. **New findings** — issues not already represented in the catalog.
3. **Catalog coverage** — every catalog ID with `PASS`, `FAIL`, `N/A`, or `UNCERTAIN`.
4. **Tests and CI reality** — commands run, commands not run, and what CI actually enforces.
5. **Scope and hygiene** — production/test/artifact line-count breakdown and unrelated files.
6. **Reviewer-comment mapping** — each current thread mapped to a finding or a reasoned false positive.
7. **Specification exclusions and accepted risks** — relevant risks that the current ticket deliberately does not solve.

End with a concise list of the smallest conceptual changes needed. Do not implement them.

## Updating the catalog

When the user explicitly asks to update this skill with new review feedback:

1. Retrieve the raw discussion and exact diff context.
2. Add the source MR and note ID.
3. Consolidate only genuinely identical root causes.
4. Preserve every note in the source-coverage index.
5. Add detection signals, consequence, clean pattern, and false-positive boundary.
6. Update the catalog date and validate the skill.

Do not rewrite history to make an earlier finding look more certain than the evidence supports.
