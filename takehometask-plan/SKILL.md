---
name: takehometask-plan
description: This skill should be used when the user asks to "plan a take-home task", "plan this engineering task", "analyse this challenge before building", "design before implementing", "research and plan", or presents any engineering assignment, technical challenge, or coding assessment that needs a thorough plan before implementation begins. This is the PLANNING HALF of the two-skill engineering workflow. Produces PLAN.md. Run takehometask-implement after the plan is approved.
---

# Engineering Task Planner

Produce a complete, staff-level design document before writing a single line of implementation code.
Output is written to `PLAN.md`. The companion skill `takehometask-implement` executes against it.

**The standard is: a staff engineer at a top-tier company who assumes full ownership of correctness, quality, and consequences. Nothing is left implicit. Nothing is left to chance during implementation.**

**Hard rule: no implementation code until `PLAN.md` exists and the user has approved it.**

---

## Execution Model

Three sequential phases. Each phase gate must be printed before the next phase starts. No exceptions.

At the end of each phase, assign an explicit confidence score from `0-100` for the completeness and correctness of that phase.
If confidence is below `98`, do not proceed. Re-read the materials, rethink the assumptions, deepen the research, or rework the plan until confidence is at least `98`.

```
Phase 0: UNDERSTAND  →  Task classification + requirements + behavioral spec + NFRs + reviewer model
Phase 1: RESEARCH    →  Domain deep-dive + architecture decisions + dependency evaluation
Phase 2: PLAN        →  Complete design doc written to PLAN.md
                              ↓
                        HARD STOP — user reviews and approves PLAN.md
                        Then: run takehometask-implement
```

---

## Phase 0: UNDERSTAND

The goal of this phase is a complete, unambiguous understanding of what must be built and what correct looks like. Every ambiguity resolved here prevents a defect in implementation.

### 0.1 Task Classification

Identify the nature of the task:
- **Greenfield** — building something new from scratch
- **Refactor/extend** — changing or improving existing code; existing behaviour must be preserved unless explicitly changed
- **Fix** — correcting broken behaviour; understand root cause before designing solution
- **Multi-component** — spans more than one system, language, or domain

For refactor/extend tasks: read all existing code before extracting requirements. Behaviour that is not mentioned in the requirements but is present in existing code is an implicit requirement.

### 0.2 Requirements Extraction

Extract every requirement from the task materials. For each one:
- Assign a number
- Quote the exact source text
- Classify as: **Absolute** (must satisfy exactly, zero deviation), **Directional** (improve in this direction), or **Implicit** (inferred from existing behaviour or domain convention)
- Flag preservation constraints explicitly — anything the task says must not change is an absolute constraint and is never a trade-off

Do not stop at the obvious requirements. Ask:
- What behaviour exists today that must be preserved?
- What is explicitly forbidden?
- What interfaces are locked?
- What delivery format is expected?

### 0.3 Behavioral Specification — MANDATORY

This is the most failure-prone step. Every planning error that produces wrong implementation can be traced to skipping or rushing this section.

For every provided input — scenario file, example, test case, sample request, existing test suite, API spec, CLI example — do the following:

1. Read it completely and in full
2. State explicitly: what input does this represent?
3. State explicitly: what is the exact correct output or behaviour?
4. Record as a row in the Behavioral Specification table

```
| ID | Input | Expected Output / Behaviour | Source | Confidence |
|----|-------|----------------------------|--------|------------|
| B1 | <describe the input precisely> | <describe the exact correct output or behaviour> | <file, line> | High / Inferred |
```

**Confidence levels:**
- **High** — output is stated explicitly in the task materials
- **Inferred** — output was determined by reasoning from context; state the reasoning

For Inferred rows: if two inputs appear similar but differ in any way, treat the difference as intentional. Reason about what that difference implies. Never collapse two distinct inputs into one expected behaviour until the distinction is fully explained.

**Do not leave any provided input without a corresponding row. Do not proceed until the table is complete.**

### 0.4 Non-Functional Requirements

For each category below, state whether it applies to this task and what the concrete requirement is:

- **Correctness** — what invariants must always hold?
- **Performance** — are there latency, throughput, or complexity requirements, explicit or implied?
- **Security** — what are the trust boundaries? What must not be exposed or injectable?
- **Reliability** — what must happen when inputs are malformed, dependencies fail, or state is partial?
- **Observability** — what must be logged, measurable, or traceable?
- **Operability** — what must a user be able to configure, override, or extend without touching code?
- **Portability** — must the solution work across environments, providers, or versions?

If a category does not apply, state why.

### 0.5 Reviewer Modelling

Infer the specific reviewer from the task context. A startup backend engineer, a distributed systems researcher, a DevOps architect, and a data engineer each look for entirely different things.

Record:
- **Reviewer type** — who is evaluating this?
- **What they care most about** — at least 6 concrete, specific things this reviewer would look for, beyond generic code quality
- **What would make them reject it** — at least 3 concrete failure modes from this reviewer's perspective

### Phase 0 Gate

Print `## Phase 0 Complete` containing:
- Requirement list (numbered, classified, quoted)
- Behavioral Specification table (every input → expected output, confidence)
- NFR table (every category with status)
- Reviewer model
- `Phase 0 confidence: <score>/100`
- If below `98`: what will be revisited before proceeding

Do not begin Phase 1 until this is printed and confidence is at least `98`.

---

## Phase 1: RESEARCH

The plan is bounded by the quality of domain knowledge. Research fills the gaps between what is known and what is needed to make correct architecture decisions.

### 1.1 Knowledge Inventory

For every domain the task touches, record:
- Domain name
- Current knowledge level: **Deep** / **Familiar** / **Shallow** / **Unknown**
- Specific gaps: what questions must be answered before designing?

All domains rated Shallow or Unknown require research. Familiar domains require verification of current best practices. Deep domains require confirming no recent shifts in the ecosystem.

### 1.2 Research Execution

For each knowledge gap, execute targeted research. Use available tools:

```bash
# Web search for current best practices
~/.pi/agent/skills/pi-skills/brave-search/search.js "<domain> <specific question> best practices" -n 5 --content

# Find high-quality reference implementations
gh search repos "<domain keywords>" --sort stars --limit 5 --json fullName,description,stargazersCount

# Read a reference repo's structure
gh api repos/{owner}/{repo}/git/trees/HEAD?recursive=1 -q '.tree[].path' | head -60
```

If research tools are unavailable: state this explicitly, proceed on training knowledge, and flag all knowledge-dependent decisions as assumptions to verify.

For each research action record: what was searched, what was found, and what architecture decision it informs.

### 1.3 Dependency Evaluation

For every external library, tool, or service the solution will use:
- Is it actively maintained?
- Is it the community standard or a niche choice a reviewer would question?
- Are there known security vulnerabilities?
- Is there a lighter-weight alternative that would serve equally well?

Reject dependencies that would make a senior reviewer question the choices.

### 1.4 Exemplar Analysis

Find and study at least one high-quality reference implementation in the target domain. Identify:
- How do top implementations structure their code?
- What testing patterns do they use?
- What configuration and packaging conventions do they follow?
- What would a reviewer familiar with this domain expect to see that a generalist might omit?

### Phase 1 Gate

Print `## Phase 1 Complete` containing:
- Knowledge inventory table (domain → level → gaps)
- Research table (gap → action → finding → decision it informs)
- Dependency decisions (library → rationale → alternatives considered)
- Domain conventions to apply (concrete list)
- `Phase 1 confidence: <score>/100`
- If below `98`: which questions remain and how Phase 1 will be repeated

---

## Phase 2: PLAN

The plan must be complete enough that a different engineer could implement it and produce a solution that passes every row in the Behavioral Specification. Every implicit decision made here becomes a defect in implementation.

### 2.1 Architecture

Design the solution from first principles:
- **Component map** — what are the major components, what is each responsible for, how do they communicate?
- **Data flow** — trace how input enters the system, is transformed, and produces output
- **Extension points** — where must the system allow new behaviour without modification to existing code?
- **Failure modes** — what can go wrong at each component boundary, and how is it handled?

For each major architectural decision: state what research finding or requirement informed it, what alternatives were considered, and why this choice is correct for this specific task and reviewer.

### 2.2 Data Models and Interface Contracts

Define every significant data structure and interface before implementation:
- Key data structures with field names, types, and invariants
- Public interfaces / APIs — method signatures, input types, output types, error types
- Configuration schema — what is configurable, what are valid values, what are defaults
- I/O formats — file formats, message formats, serialisation contracts

These are contracts. Implementation must honour them exactly. Vague interfaces produce vague implementations.

### 2.3 Component Plan

List every file and module in the final submission:

```
path/to/component
  Purpose: single sentence
  Responsibility: what this owns and nothing else
  Public interface: key functions / classes / exports
  Dependencies: what it uses
  Informed by: which research finding or requirement drove this design
```

No file should be left out. No file should have an unclear purpose.

### 2.4 Behavioral Compliance Map

For every row in the Phase 0 Behavioral Specification, record which component produces the correct output:

```
| Spec ID | Input | Expected Output | Implemented by | How verified |
|---------|-------|----------------|----------------|--------------|
| B1      | <input> | <expected> | path/to/component, function name | unit test T1 |
```

This is the traceability chain from requirement to code to test. Every row must be covered.

### 2.5 Error Taxonomy

Enumerate every error state the system can encounter:
- What causes it
- What the system does (fail fast, degrade gracefully, log and continue)
- What error message or signal is produced
- Whether it is tested

No error should be handled silently. No error should crash the system without a diagnostic.

### 2.6 Test Plan

Design the test suite before writing any tests:

**Test tiers:**
- Unit — pure logic, isolated from I/O
- Integration — component interactions
- End-to-end — the full stack from entrypoint to output
- Acceptance — one test per Behavioral Specification row

**DI strategy:** how side effects (I/O, network, time, randomness) are isolated in tests. Every side effect must be injectable — no monkey-patching, no stdout capture when a clean seam exists.

**Negative cases (mandatory):** at least one test per trust boundary that validates malformed input, conflicting state, missing fields, and boundary values.

**Test naming:** every test name must state what is being verified, not how. A failing test name must tell a reviewer exactly what broke.

### 2.7 Operational Considerations

Address each of the following or explicitly mark N/A with reason:
- **Configuration** — secrets never in source; `.env.example` documents all required vars
- **Packaging** — dependencies declared and pinned; reproducible install from a clean environment
- **Task runner** — `Makefile` or equivalent with `test`, `lint`, `build`, `run` targets
- **Documentation** — README covering: what it does, prerequisites, install, run, test, design decisions
- **Production stubs** — resource limits, health probes, security contexts where the domain requires them

### 2.8 Risk Register

Identify the top risks to a correct, high-quality submission:

```
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| <specific risk> | H/M/L | H/M/L | <concrete action> |
```

Include at minimum: correctness risks, constraint-violation risks, domain-convention gaps, and reviewer-specific risks identified in Phase 0.

### 2.9 Engineering Principles Checklist

For each principle, state: applies or not, and exactly how it is satisfied:

1. **DI for side effects** — all I/O, external calls, and output injectable; default to real implementation
2. **Input validation at every trust boundary** — types, ranges, required fields, structural constraints; fail with specific descriptive errors
3. **Resource and state lifecycle** — every resource acquired is released; every completed state entry is cleaned up; no unbounded accumulation
4. **Fail fast with diagnostic errors** — errors name what went wrong, what was expected, what was received; no silent failures
5. **Single responsibility** — each module has one reason to change; I/O and computation are separated
6. **Contract preservation** — every locked interface is listed; implementation will be diffed against original
7. **Configuration hygiene** — secrets never in code; all env vars documented; schema validation where ecosystem supports it
8. **Vendor abstraction** — if portability is hinted, implement the abstraction, not just a README note
9. **Production readiness** — resource limits, security contexts, health probes present as stubs where domain requires
10. **Observability** — errors are logged with context; structured output where appropriate

### 2.10 Definition of Done

State explicitly what "done" means for this task. A submission is complete when:
- Every Behavioral Specification row passes
- Every Requirement is satisfied
- All tests pass from a clean install
- README commands work without undeclared preconditions
- Every Engineering Principles Checklist item is satisfied or explicitly N/A
- Red-team review (Phase 4) finds no fixable open items

### Phase 2 Gate — Write PLAN.md

Before writing the final `PLAN.md`, perform a replan pass:
- challenge every major assumption
- look for missing components, tests, failure modes, or reviewer objections
- ask whether a different engineer could implement from this plan with no hidden decisions
- if the answer is not a confident yes, rework the plan before finalizing it

Write the full plan to `PLAN.md` in the working directory. The file must contain all sections from 2.1 through 2.10, plus the Phase 0 outputs (requirements, behavioral spec, NFRs, reviewer model) and the Phase 1 outputs (domain conventions, dependencies).

Then print:

```
## Phase 2 Complete

PLAN.md written to: <absolute path>
Phase 2 confidence: <score>/100

--- HARD STOP ---

Review PLAN.md before running takehometask-implement. Verify:
  1. Every Behavioral Specification row has an unambiguous expected output
  2. Every absolute constraint is listed and understood
  3. Every component in the Component Plan has a clear purpose
  4. The Behavioral Compliance Map covers every spec row
  5. The Definition of Done is complete

Approve the plan, then run: takehometask-implement
```

If confidence is below `98`, do not stop at a weak plan. Return to the relevant earlier phase, rethink, re-research, and replan until confidence is at least `98`.

**Do not write any implementation code. Do not proceed. Wait for explicit approval.**

---

## Quality Bar for PLAN.md

A plan meets the staff-engineer standard when:
- A different engineer could implement from it and produce the same correct result
- Every design decision is traceable to a requirement, a research finding, or a stated principle
- Every input the system must handle has an explicitly stated expected output
- Every error the system can encounter is named and handled
- No assumption is implicit — if it is not written down, it does not exist

---

## Mindset

Approach every task as if the consequences of a wrong implementation fall entirely on you. Read all provided materials completely before forming any opinion. Treat every provided example, scenario, or test input as a binding specification, not an illustration. When two inputs differ in any way, assume the difference is intentional and reason about what it specifies before designing. Sophistication in architecture does not substitute for correctness. A correct simple solution beats an incorrect elegant one every time.
