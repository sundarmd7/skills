# H24 reviewer issue catalog

Last updated: 2026-08-06

Human feedback captured: 35 non-system notes across the three source MRs (14 on !259, 21 on !271, 0 on !378). These notes consolidate into the historical findings below; note count and root-cause count are intentionally different.

## Contents

1. [Source merge requests](#source-merge-requests)
2. [MR !259 findings](#mr-259-findings)
3. [MR !271 findings](#mr-271-findings)
4. [Cross-MR pre-review findings](#cross-mr-pre-review-findings)
5. [Source-note coverage](#source-note-coverage)

## Source merge requests

- Backend MR [!259](https://git.talsen.team/heimat24/findus-gpt/base_backend/-/merge_requests/259): delayed KI-Note summary and exports; merged. Human review notes `41680`–`41692` and `41795`.
- Backend MR [!271](https://git.talsen.team/heimat24/findus-gpt/base_backend/-/merge_requests/271): Part 3 AssemblyAI provider workflow; open. Human review notes `42686`–`42698` and `42751`–`42781`.
- Frontend MR [!378](https://git.talsen.team/heimat24/findus-gpt/base_frontend/-/merge_requests/378): Part 3 frontend flow; open. No human reviewer discussions were present when this catalog was created. Cross-MR frontend findings below still apply.

## MR !259 findings

### H24-001 — Duplicate polling phases and budgets

**Source:** notes `41680`, `41681`.

**Failure pattern:** One provider lifecycle is represented by separate polling phases, counters, intervals, or timeout budgets even though one authoritative status loop can observe every transition.

**Detection:** Count polling loops, counters, sleep intervals, and total budgets. Identify whether the second phase observes a genuinely independent resource or merely waits for a later state of the same resource.

**Consequence:** More states, inconsistent terminal behavior, slower completion detection, and duplicated retry logic.

**Clean pattern:** One loop owned by the lifecycle owner. Capture an intermediate usable result once when available; continue until the authoritative done/error/timeout state.

**False-positive boundary:** Separate loops are acceptable only for independently owned resources with independently documented lifecycles.

### H24-002 — Silent fallback on broken provider contracts

**Source:** notes `41680`, `41682`, `41687`, `41688`.

**Failure pattern:** `isinstance(value, expected) else {}`, nested type-guard ladders, or default-empty containers allow malformed present provider data to continue as a plausible success.

**Detection:** Search untrusted response handling for `isinstance`, `or {}`, `or []`, broad `.get()` chains, skipped malformed entries, or coercion to defaults. Determine whether missing is contractually optional or malformed data is being hidden.

**Consequence:** Contract drift becomes corrupted successful data and is difficult to observe.

**Clean pattern:** Validate once at the provider boundary with strict, narrow Pydantic models. Permit absence only for documented optional fields; fail loudly through the existing internal error path for malformed present fields.

**False-positive boundary:** `payload.get("optional_field")` is acceptable when absence is explicitly part of the provider contract. Validation that raises is not the silent-fallback problem.

### H24-003 — Terminal error depends on whether fallback data exists

**Source:** note `41683`.

**Failure pattern:** A provider `failed` or `error` state terminates only when no intermediate result exists; otherwise polling continues even though the provider state is terminal.

**Detection:** Inspect terminal-state conditions for extra guards such as `and result is None`.

**Consequence:** The worker burns its entire timeout budget for a result that can never improve.

**Clean pattern:** Terminal provider states always stop polling. Persist a previously captured usable result according to the documented fallback policy.

### H24-004 — Same provider operation has multiple call sites and policies

**Source:** notes `41686`, `41795`.

**Failure pattern:** The same fetch method is invoked in success, failure, and done branches with different retry or parsing policies.

**Detection:** Count call sites for each provider operation and compare their exception handling, retryability classification, normalization, and logging.

**Consequence:** Identical transient failures produce different outcomes depending on branch order.

**Clean pattern:** One fetch decision and one error policy per loop iteration. Normalize through one owner.

### H24-005 — Retryable fetch failure becomes a failed transcription

**Source:** notes `41684`, `41685`.

**Failure pattern:** A transcript fetch made at `transcribed` or `done` escapes to the outer failure handler on a retryable 5xx/timeout.

**Detection:** Trace every network call to the nearest handler. Confirm retryable errors consume the same bounded attempt budget and non-retryable errors stop immediately.

**Consequence:** A transient provider failure discards otherwise recoverable work.

**Clean pattern:** Apply one retry policy consistently to every fetch of the same resource.

### H24-006 — Provider parsing lives in worker orchestration

**Source:** note `41688`.

**Failure pattern:** The Celery task traverses provider-specific nested payloads and interprets summary sentinels or response shapes.

**Detection:** Look for provider field names and nested parsing in task/orchestration modules.

**Consequence:** The worker mixes lifecycle, transport schema, and normalization responsibilities.

**Clean pattern:** Provider models validate the raw response; a normalizer owns provider-to-domain conversion; the worker consumes typed normalized data.

### H24-007 — Misleading or synthetic observability

**Source:** note `41689`.

**Failure pattern:** Log text names the wrong operation or reports synthetic elapsed time derived from retry counters rather than a clock.

**Detection:** Compare messages with the operation inside the `try`; verify time values come from real elapsed-time measurement.

**Consequence:** Incident diagnosis follows the wrong failing component or timing assumption.

**Clean pattern:** Name the exact operation and status. Omit synthetic timing unless real elapsed time is measured.

### H24-008 — Character-by-character text wrapping

**Source:** note `41690`.

**Failure pattern:** Rendering repeatedly measures a growing string one character at a time and may split words.

**Detection:** Look for loops appending characters and measuring the whole candidate each iteration.

**Consequence:** Quadratic-like measurement work and poor PDF/DOCX output.

**Clean pattern:** Split on whitespace, measure words, and wrap at word boundaries using the established transcript renderer.

### H24-009 — Empty optional output section

**Source:** note `41691`.

**Failure pattern:** A heading is rendered for `""` or whitespace-only optional content.

**Detection:** Inspect conditions using only `is not None` around optional rendered sections.

**Consequence:** Bare headings appear in generated documents.

**Clean pattern:** Normalize blank content to `None` or use a truthy normalized string before rendering the complete section.

### H24-010 — Duplicated branch logic instead of one decision

**Source:** note `41795`.

**Failure pattern:** Success and exception branches perform the same transcript fetch or use separately named status collections for one retry policy.

**Detection:** Compare adjacent branches for repeated calls, normalization, status classification, and logging.

**Consequence:** More code with subtle policy drift.

**Clean pattern:** Decide whether to fetch once, execute once, and apply one shared retryable-status policy.

### H24-011 — Tests treated as approved before structural code settles

**Source:** note `41692`.

**Failure pattern:** Tests are assumed reviewed because they pass, even though the reviewer deferred test review until the expected refactor was complete.

**Detection:** Check whether structural changes invalidate mocks, seams, assertions, or coverage claims; inspect tests again after the final code shape.

**Consequence:** Tests preserve the rejected implementation rather than the required behavior.

**Clean pattern:** Re-review and rerun focused tests after structural feedback is resolved, then verify CI executes them.

## MR !271 findings

### H24-012 — Multiple unreleased migrations for one atomic feature

**Source:** notes `42686`, `42687`.

**Failure pattern:** Consecutive new migrations from the same unmerged ticket separately change one existing feature table.

**Detection:** Compare new migration versions with the target branch and deployment history. Determine whether any has reached a shared environment that establishes immutable history.

**Consequence:** Unnecessary migration history and reviewer noise.

**Clean pattern:** Before release, combine the related statements into one coherently named migration and update migration tests/docs.

**False-positive boundary:** Never rewrite an already released migration. A disposable test environment may require repair after an unreleased checksum changes.

### H24-013 — Discovery and research artifacts shipped in a product MR

**Source:** notes `42688`, `42693`, `42695`, `42697`, `42698`.

**Failure pattern:** Experiments, discovery runners, research PDFs/READMEs, generated provider evidence, signed URLs, or discovery-only ignore rules are committed with production implementation.

**Detection:** Categorize line counts by production, tests, scripts, docs, and generated artifacts. Inspect every large nonproduction file for ticket runtime relevance.

**Consequence:** Inflated MR, sensitive/provider evidence risk, and obscured production changes.

**Clean pattern:** Keep discovery evidence local or in an explicitly approved research location outside the product MR. Commit only durable product documentation requested by the repository.

### H24-014 — Unrelated existing file removed without justification

**Source:** note `42694`.

**Failure pattern:** A pre-existing teammate-owned utility disappears while simplifying a ticket-specific experiment.

**Detection:** Review every deletion with history/blame and connect it to an explicit ticket requirement.

**Consequence:** Accidental regression and loss of reviewer trust.

**Clean pattern:** Preserve unrelated files. If removal is genuinely required, explain the reason and callers checked in the MR.

### H24-015 — Handwritten parsing duplicates a Pydantic contract

**Source:** notes `42751`, `42752`.

**Failure pattern:** Custom functions manually parse integers/JSON, trim strings, validate collections, and transport error codes for a request contract.

**Detection:** Look for `int(...)`, `json.loads(...)`, loops of `isinstance`, custom validation exceptions, and tuple returns near FastAPI boundaries.

**Consequence:** Longer code, edge-case coercion, and an implicit contract reviewers must reconstruct.

**Clean pattern:** One explicit strict Pydantic request/options model with narrow validators only where wire-format adaptation is necessary. Preserve documented public error codes.

**False-positive boundary:** Multipart form encoding may require a small `mode="before"` JSON decoder. That decoder does not justify reimplementing the whole model.

### H24-016 — Validated model dumped to dictionary and revalidated

**Source:** note `42753`.

**Failure pattern:** Endpoint code calls `model_dump()` and a service then repeats primitive type checks on the resulting dictionaries.

**Detection:** Trace Pydantic inputs through conversions and downstream `isinstance` checks.

**Consequence:** Type safety is discarded and code duplicates validation.

**Clean pattern:** Pass typed models or a narrow typed value object directly. Keep semantic rules that Pydantic does not guarantee, such as observed-label membership and duplicate mapping detection.

### H24-017 — Ambiguous duplicated constants with different semantics

**Source:** note `42757`.

**Failure pattern:** Two modules declare the same generic constant name with different values, making reviewers assume inconsistent validation.

**Detection:** Search duplicated constant names and trace both call paths.

**Consequence:** Confusing contract and accidental unification of distinct limits.

**Clean pattern:** Name constraints for their domains, such as provider candidate versus local display rename.

**False-positive boundary:** The original `35` and `100` limits are separate rules. Pre-transcription AssemblyAI candidate names are not the same operation as post-transcription local renaming. Do not unify them without a product/provider decision.

### H24-018 — Manual `isinstance` tree models an external response

**Source:** note `42760`.

**Failure pattern:** Nested dictionaries for provider transcript, utterance, words, or speaker-identification data are validated field by field with `isinstance`.

**Detection:** Look for `dict[str, Any]` plus repeated shape guards across one external payload.

**Consequence:** Verbose response contracts with gaps, inconsistent coercion, and hard-to-track edge cases.

**Clean pattern:** Strict Pydantic models for only the consumed provider fields, with extra provider fields ignored unless the contract requires forbidding them. Convert validation errors to the established internal provider error path.

### H24-019 — Primitive normalized metadata despite an existing type

**Source:** note `42761`.

**Failure pattern:** A normalized result advertises `meta: dict[str, Any]` although the domain already defines `TranscriptionTranscriptMeta`.

**Detection:** Compare TypedDict/dictionary fields with existing domain models.

**Consequence:** Callers use string keys and `.get()` instead of checked attributes.

**Clean pattern:** Reuse the existing concrete domain type and serialize once at the persistence/API boundary.

### H24-020 — Callback-heavy dependency injection hides side effects

**Source:** note `42765`.

**Failure pattern:** A short workflow receives many callbacks such as `before_submit`, `on_submitted`, and `before_result`, plus injected `sleep` and retry values. Callbacks perform database or deletion-lifecycle work not visible in the function contract.

**Detection:** Count parameters and classify each as domain input, real collaborator, policy, test seam, or hidden side effect. Flag production callbacks introduced mainly to make unit tests convenient.

**Consequence:** Long parameter lists, unclear ordering, and the same overengineered seam pattern previously rejected.

**Clean pattern:** Keep upload/check/submit/persist orchestration explicitly in its existing owner (the worker). Retain one focused polling helper. Use the real worker/database boundary for lifecycle tests.

**False-positive boundary:** Inject a collaborator only when runtime substitution is a real architectural requirement. Do not “fix” callback clutter by wrapping it in another dataclass, protocol, or manager.

### H24-021 — Free-form strings represent a closed outcome set

**Source:** notes `42769`, `42770`, `42772`, `42773`, `42774`.

**Failure pattern:** A function returns repeated literals such as `missing`, `active`, `awaiting_provider_id`, `cleanup_pending`, and `deleted` while annotated only as `str`.

**Detection:** Search repeated status literals and all comparisons/returns.

**Consequence:** Typos and incomplete handling are invisible to type checking.

**Clean pattern:** One small `str, Enum` owned by the domain operation; serialize `.value` only at task/API boundaries.

### H24-022 — Real provider failure is discarded

**Source:** note `42781`.

**Failure pattern:** A terminal provider payload raises a generic error without its provider reason, or the final retryable transport exception is replaced by a timeout.

**Detection:** Trace `payload["error"]`, the last caught transport exception, and the exception raised after attempt exhaustion.

**Consequence:** Operations cannot distinguish provider failure, transport exhaustion, and genuine processing timeout.

**Clean pattern:** Log or attach the real internal cause while preserving a generic safe user-visible failure. Raise the last retryable fetch error when fetch attempts, rather than processing status, exhausted the budget.

**False-positive boundary:** A payload with terminal `status="error"` already exits immediately in the reviewed code; it does not itself fall through to timeout. Preserve the valid observability concern without repeating that inaccurate sequence.

## Cross-MR pre-review findings

These findings were identified during the read-only audits of the same three-MR body of work. They were not all human inline comments, but the guard must check them before declaring a future MR ready.

### H24-023 — Local polling deadline permanently fails valid slow provider work

Do not convert a still-processing remote job into a permanent local failure merely because one worker-held polling window ended. Check persisted provider IDs, resumability, total deadline ownership, and reconciliation behavior. A longer blocking sleep loop is not automatically the right fix.

### H24-024 — Frontend polling stops earlier and exits silently

Ensure the frontend observation window cannot silently end before the backend lifecycle can complete. On exhaustion, perform a final refresh and expose a truthful state or retry path. Swallowed fetch errors and silent loop exit are failures.

### H24-025 — Mocked integration passes while the live provider capability fails

Mocks prove local request shape, not account entitlements, regional endpoint authorization, or live response schema. For provider-dependent features such as summaries, require bounded live smoke evidence when authorized and clearly separate configuration failure from transcript success.

### H24-026 — CI does not execute the tests used as evidence

Inspect pipeline jobs rather than the green badge. Backend unit tests, frontend type checking, linting, and focused component tests must be mapped to actual CI commands. Report ignored TypeScript/build lint errors.

### H24-027 — Test warnings and weak test-only types are accepted as green

React `act(...)` warnings, unawaited async state, `props: any`, broad `(global as any)`, or disabled diagnostics are review findings even when Jest exits zero. Prefer explicit test types and await visible state transitions.

### H24-028 — Unnecessary repository-wide configuration change

Flag Babel, TypeScript, lint, build, or test-runner changes unless the feature demonstrably requires them. A local test convenience is not enough to change global compilation behavior.

### H24-029 — Required deployment configuration absent from the canonical template

Compare every newly required environment key with the canonical template and deployment documentation without reading or printing secret values. Missing placeholders are deployment blockers; optional defaults should not be presented as required secrets.

### H24-030 — Async refresh contract weakened to accommodate a fire-and-forget caller

If a child awaits `onRefresh`, every caller must return the refresh promise and the prop should remain `() => Promise<void>`. Do not widen it to `void | Promise<void>` and then exit the saving state before refreshed data arrives.

### H24-031 — Tests subclass a concrete provider without honoring its contract

Flag test doubles that inherit a concrete network client but skip initialization or most behavior. Prefer a small real collaborator contract only when substitution is architectural; otherwise use composition or a narrowly typed fake without speculative abstraction.

### H24-032 — Normalizer is re-exported through a middle-man service

Import normalization from its owning module. Do not make another service import and re-export it merely to preserve an old import path unless that facade is an intentional public boundary.

### H24-033 — Input cleanup silently changes invalid user input into valid input

Do not filter empty comma-separated speaker candidates before validation if the contract says invalid values must not fail silently. Distinguish an entirely blank optional field from malformed entries such as `Ada,,Grace`.

### H24-034 — Lifecycle tests stop below the worker/database boundary

Callback-only helper tests do not prove provider-ID persistence, deletion markers, publication suppression, transaction locking, or cleanup ordering. Critical lifecycle races require tests at the owning worker/database boundary.

### H24-035 — Explicit acceptance tests required by the plan are absent

Check the specification line by line for omitted test cases, including optional-field omission and structured frontend error messages. Passing neighboring tests is not evidence for an untested contract.

### H24-036 — Review invents architecture explicitly excluded by the ticket

Do not convert a documented scope boundary into a blocking defect. Quote the governing specification before requesting a webhook, outbox, reconciliation sweep, new status endpoint, frontend polling mechanism, runtime capability discovery, or other deliberately excluded subsystem.

For Part 3 deletion specifically, exhausted bounded cleanup may leave the local item hidden and retain cleanup state; the approved plan excludes an outbox, reconciliation sweep, extra deletion-status endpoint, and frontend deletion polling. Report this as an accepted residual risk, not a new P1 defect. It becomes a defect only if the implementation violates the bounded cleanup behavior or loses the retained state promised by the plan.

## Source-note coverage

This index ensures no human technical comment is lost during consolidation.

| MR | Note | Catalog coverage |
|---|---:|---|
| !259 | 41680 | H24-001, H24-002 |
| !259 | 41681 | H24-001 |
| !259 | 41682 | H24-002 |
| !259 | 41683 | H24-003 |
| !259 | 41684 | H24-005 |
| !259 | 41685 | H24-005 |
| !259 | 41686 | H24-004 |
| !259 | 41687 | H24-002 |
| !259 | 41688 | H24-002, H24-006 |
| !259 | 41689 | H24-007 |
| !259 | 41690 | H24-008 |
| !259 | 41691 | H24-009 |
| !259 | 41692 | H24-011 |
| !259 | 41795 | H24-004, H24-010 |
| !271 | 42686 | H24-012 |
| !271 | 42687 | H24-012 |
| !271 | 42688 | H24-013 |
| !271 | 42693 | H24-013 |
| !271 | 42694 | H24-014 |
| !271 | 42695 | H24-013 |
| !271 | 42697 | H24-013 |
| !271 | 42698 | H24-013 |
| !271 | 42751 | H24-015 |
| !271 | 42752 | H24-015 |
| !271 | 42753 | H24-016 |
| !271 | 42757 | H24-017 |
| !271 | 42760 | H24-018 |
| !271 | 42761 | H24-019 |
| !271 | 42765 | H24-020 |
| !271 | 42769 | H24-021 |
| !271 | 42770 | H24-021 |
| !271 | 42772 | H24-021 |
| !271 | 42773 | H24-021 |
| !271 | 42774 | H24-021 |
| !271 | 42781 | H24-022 |

MR !378 had no human reviewer notes at catalog creation time. Add them here immediately when they arrive; do not overwrite the cross-MR frontend findings.
