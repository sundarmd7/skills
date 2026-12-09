---
name: agent-bus
description: Repo-agnostic multi-agent coordination protocol using gitignored sticky-note markdown files (agent-bus/BOARD.md + slot files) supporting Thin Conductor mode (1 chat dispatching isolated subagents), Teamwork Conductor mode (/teamwork swarms with workspace isolation, strict stage gates, and read-only verifiers), and Parallel-Tab mode (chat1.md..chatN.md). Use when the user mentions agent-bus, BOARD.md, chat1.md..chat5.md, wants one agent or /teamwork to coordinate multiple modules reliably without context overload, wants to hand off work across chats, or wants to initialize/reset multi-agent coordination in any repo.
---

# Agent Bus — Universal Multi-Agent Coordination Protocol

A lightweight, repo-agnostic `.md` protocol for coordinating work across multiple modules in **any** project without context overload, silent file collisions, or manual copy-pasting.

## Three Modes, One Disk Bus

1. **Conductor Mode (Default — 1 Chat + Subagents):**
   - You talk to **one** Thin Conductor chat. Under the hood it delegates module work to fresh isolated specialist subagents, runs a separate read-only Verifier, updates `agent-bus/` silently, and only escalates real decisions.
2. **Teamwork Conductor Mode (`/teamwork` + `agent-bus` — Long Autonomous Runs):**
   - Combines `/teamwork`'s live worker board + `workspace: "share"` isolation with `agent-bus` discipline: short `<= 10`-line board receipts, strict stage-by-stage gates, read-only Verifier per stage, 2-retry circuit breaker, and disk state mirrored to `agent-bus/BOARD.md`.
   - Read [CONDUCTOR.md](CONDUCTOR.md) for both Conductor Mode and Teamwork Conductor Mode rules.
3. **Parallel-Tab Mode (Optional — Multiple Human-Steered Chats):**
   - Separate sidebar tabs (`chat1.md`..`chatN.md`) for deep independent brainstorming; each tab owns its own sticky note and row in `BOARD.md`. A Conductor or `/teamwork` run can read handoffs left by manual tabs seamlessly.

## The 6 Non-Negotiable Guardrails

1. **Thin Conductor (Zero Context Overload):** The Coordinator/Conductor NEVER reads large codebases, raw logs, or verbose dumps into its own context. It reads ONLY `agent-bus/BOARD.md`, `<= 60`-line sticky notes, and `<= 10`-line specialist receipts.
2. **Sticky Note, Never Storage:** `agent-bus/*.md` files are disposable `<= 60`-line sticky notes. Always save durable specs, prompts, research, and code in permanent repo files (`docs/`, `plans/`, `research/`, etc.) and link them from the sticky note.
3. **Exclusive File Ownership (Zero Silent Damage):** Check `Files Being Edited` in `BOARD.md` before every dispatch. Never run two editing workers concurrently in the same working copy on overlapping paths — sequence them or isolate writers via `workspace: "share"` / `"branch"` (or `git worktree`).
4. **Independent Verification (Zero Self-Grading Slop):** A worker that writes code or artifacts NEVER has final sign-off alone. Run a separate read-only Verifier + concrete tests/gates before accepting or merging work.
5. **Decision-Only Escalation (Zero Postman Work):** Handle routing, lock sequencing, `.md` updates, and mechanical retries (up to 2 cycles) silently. Escalate **only** real human decisions (taste, architecture trade-offs, ambiguity, chosen checkpoints, or 3rd-strike failures).
6. **Single-Writer + Discretionary Reset:** One writer per sticky note (overwrite in place). Never wipe a slot unless the user explicitly resets it or starts a new task in that slot.

## Quick Workflows

### Bootstrap in Any Repo
```bash
bash ~/.agents/skills/agent-bus/scripts/init_bus.sh 5
```
Creates gitignored `agent-bus/BOARD.md` + `chat1.md`..`chat5.md` (safe to re-run with a larger number to add slots). Optionally copy the short `AGENTS.md` snippet from [TEMPLATES.md](TEMPLATES.md).

### Run as Conductor or `/teamwork` Conductor
1. Read `agent-bus/BOARD.md` + relevant sticky notes (`<= 60` lines each) and [CONDUCTOR.md](CONDUCTOR.md).
2. Map tasks into strict sequential stages vs. safe parallel waves (disjoint paths or `workspace: "share"`).
3. Dispatch scoped specialist worker(s) with explicit `Owned Paths`, durable inputs, verification commands, and `<= 10`-line receipt cap.
4. Run an independent read-only Verifier + real gates before merging/accepting; mirror progress to `agent-bus/BOARD.md` + sticky notes; report concisely.

### Reset a Slot
```bash
bash ~/.agents/skills/agent-bus/scripts/init_bus.sh --reset N
```

## References
- Conductor & `/teamwork` dispatch loop, brief template, verifier & circuit breakers: [CONDUCTOR.md](CONDUCTOR.md)
- Templates (`BOARD.md`, sticky note, `AGENTS.md` snippet): [TEMPLATES.md](TEMPLATES.md)
- Bootstrap & reset script: [scripts/init_bus.sh](scripts/init_bus.sh)
