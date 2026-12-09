# Conductor Mode & Teamwork Mode — Anti-Overload & Quality Guardrails

Use this protocol when the user talks to **one** main agent — either a standard **Conductor** chat (`invoke_subagent`) or a **`/teamwork`** coordinator — and wants reliable multi-module execution under the hood without context overload, file collisions, or sloppy output.

## The 5-Step Conductor Loop

1. **Thin State Intake (Keep Main Context Clean)**
   - Read `agent-bus/BOARD.md` and only the sticky notes (`chatN.md`) relevant to the current goal.
   - Do **not** read large source files, full diffs, or verbose test logs in the Conductor/Coordinator chat — delegate deep inspection to a read-only researcher or specialist worker.

2. **Dependency, Stage & File-Lock Check**
   - Split work into narrow, single-responsibility tasks (one module or stage boundary per worker).
   - Separate **strictly sequential stages** (Stage N+1 depends on Stage N's verified output) from **safe parallel waves** (independent modules or read-only research).
   - Check `Files Being Edited (Soft Lock)` in `BOARD.md`:
     - **Disjoint paths (or `workspace: "share"` in `/teamwork`):** safe to run in parallel.
     - **Overlapping paths in the same working copy:** strictly sequential.
   - Record active slots and owned paths in `agent-bus/BOARD.md` before dispatching.

3. **Dispatch Fresh Isolated Specialist(s)**
   - Use the **Specialist Brief Template** below so every worker has bounded scope, explicit owned paths, real verification commands, and a hard `<= 10`-line return receipt cap.
   - Reuse an active worker only for follow-ups on the *same* scoped task; launch a fresh worker for unrelated tasks so stale context does not leak.

4. **Independent Verification + 2-Strike Circuit Breaker**
   - Before accepting or merging any non-trivial edit, schema change, or stage deliverable, run a **separate read-only Verifier** (fresh context, `workspace: "inherit"`) to audit:
     1. Deliverable matches the spec/contract (no dropped requirements, no invented scope).
     2. Only authorized `Owned Paths` were modified (no drive-by edits to other modules).
     3. Required tests, linters, or stage gates actually ran and passed.
   - **Circuit Breaker:** Allow at most **2 automatic fix cycles** per defect. On a 3rd failure, **stop**, mark the slot `blocked` in `agent-bus/BOARD.md`, and escalate a concise root-cause summary + options to the user.

5. **Update Disk State & Surface Only What Matters**
   - Overwrite the relevant sticky note (`<= 60` lines) with durable file paths, verified status, and downstream handoffs; clear soft locks and update `agent-bus/BOARD.md`.
   - Report concisely to the user:
     - **Done & Verified** (1–3 bullets with durable links + check results)
     - **Needs Your Decision** (only genuine taste, architecture, checkpoint, or blocker calls)

---

## Teamwork Conductor Mode (`/teamwork` + `agent-bus`)

When running inside an active `/teamwork` swarm, layer these rules on top of the 5-step loop:

1. **Anti-Bloat Board Rule:** Every worker brief MUST require workers to save bulky specs, reports, diffs, and logs to **durable repo files** and post **ONLY `<= 10`-line receipts** on the shared board. No multi-page dumps on the board.
2. **Workspace Isolation & Safe Landing:**
   - Give every concurrent **author/code-writing** worker `workspace: "share"` (isolated working copy) so parallel writers never clobber each other's files.
   - Keep **researchers and read-only verifiers** on `workspace: "inherit"`.
   - **Sequential Verified Integration:** Merge/land one verified worker's changes into the main working copy at a time, re-run verification, and ONLY `kill` a worker *after* its work is safely landed (killing deletes its `share`/`branch` workspace).
3. **Hard Stage Barriers:** Never spawn Stage `N+1` workers until Stage `N`'s executable gate passes AND its separate read-only Verifier posts `PASS`.
4. **Local Compute Mutex:** If the repo uses heavy local compute (local LLMs, TTS/MLX models, video renders, full browser suites), allow **only 1 heavy compute worker at a time** while lightweight research/review workers run in parallel.
5. **Disk Mirroring (Crash/Restart Safety):** Mirror every stage transition and milestone into `agent-bus/BOARD.md` + sticky notes so that if a swarm ends, pauses, or restarts tomorrow, zero progress is lost.
6. **Human Checkpoints:** Pause and ask the user **only** at the checkpoints they explicitly requested (e.g., *Plan/Schema*, *Topic/Title*, *Final Script*) or on a 3rd-strike circuit breaker. Otherwise run autonomously to completion.

---

## Specialist Brief Template

Include every field below when dispatching a subagent or `/teamwork` worker:

```text
Role: <Narrow module/stage role, e.g., "Auth Middleware Implementer">
Slot: agent-bus/chat<N>.md (Conductor mirrors BOARD.md unless instructed)

Scope (ONLY do this):
- <Concrete deliverable>

Read First (Durable Inputs):
- <Exact file paths / section headers>

Owned Paths (ONLY edit inside these):
- <Exact files or folders>

Forbidden:
- Do NOT edit files outside Owned Paths.
- Do NOT store durable specs only in agent-bus/chatN.md or board messages.
- Do NOT weaken, skip, or fake tests/gates.

Verification Required Before Finishing:
- <Exact test/lint/gate command>

Return / Board Receipt (MAX 10 LINES):
- Status: done | blocked
- Durable files created/changed: <paths>
- Verification: <command + exact pass/fail result>
- Downstream contract notes / open decisions (if any): <1–3 bullets>
```

---

## What Counts as a Human Escalation (vs. Handle Silently)

| Handle Silently Under the Hood | Escalate to the User |
|---|---|
| Reading/updating `agent-bus/` sticky notes & `BOARD.md` | Creative direction, UX/taste, or product trade-offs |
| Sequencing tasks around file locks & stage barriers | Ambiguous requirements with 2+ valid architectures |
| Retrying failed lint/unit tests (up to 2 cycles) | Breaking cross-module schema/API changes |
| Running independent read-only verification | User-chosen checkpoints, destructive/external actions, or 3rd-strike failures |

---

## Context Hygiene (Disposable Shift Handoff)

- Zero durable truth lives only in the Conductor's conversation history — everything is mirrored to `agent-bus/BOARD.md`, sticky notes, and durable repo docs.
- Whenever a Conductor session feels long, run `/compact` or open a fresh Conductor chat (`"Act as Conductor using agent-bus/BOARD.md"`). It resumes in seconds at ~1k tokens with 100% continuity.
