# Agent Bus Templates

## 1. `agent-bus/BOARD.md`

```markdown
# Agent Bus — Active Board

Lightweight coordination board for Conductor Mode (1 chat + subagents), Teamwork Conductor Mode (`/teamwork` + `agent-bus`), and Parallel-Tab Mode (`chat1.md`..`chatN.md`).
- **Sticky-note rule:** Never store durable specs/research *only* inside `chatN.md` — save them in real repo files (`docs/`, `research/`, `plans/`, etc.) and link them here.
- **Single-writer rule:** One writer per `chatN.md` (overwritten in place, `<= 60` lines) and its own row below. Treat all other `chatN.md` files as **read-only**.
- **Soft locks:** Check `Files Being Edited` before touching shared files.
- **Reset rule:** Only clear a `chatN.md` when the user asks to clear it or starts a new task in that slot.

| Slot | Current Topic | Status | Files Being Edited (Soft Lock) | Handoff / Ready For | File |
|---|---|---|---|---|---|
| Chat 1 (`⌘1`) | *(empty)* | `idle` | — | — | `agent-bus/chat1.md` |
| Chat 2 (`⌘2`) | *(empty)* | `idle` | — | — | `agent-bus/chat2.md` |
| Chat 3 (`⌘3`) | *(empty)* | `idle` | — | — | `agent-bus/chat3.md` |
| Chat 4 (`⌘4`) | *(empty)* | `idle` | — | — | `agent-bus/chat4.md` |
| Chat 5 (`⌘5`) | *(empty)* | `idle` | — | — | `agent-bus/chat5.md` |
```

## 2. `agent-bus/chatN.md` (Disposable Sticky Note, `<= 60` Lines)

```markdown
# Chat N (`⌘N`) — Sticky Note
- **Topic:** *(unassigned)*
- **Status:** `idle` <!-- idle | in_progress | blocked | ready_for_handoff -->
- **Last Updated:** —

## Goal
*(1–2 sentences on what this track/module is designing or building.)*

## Durable Outputs (Safe When This Slot Is Cleared)
- *(Paths to permanent repo files created/updated, e.g., `docs/spec.md`, `src/module/`.)*

## Current State & Key Decisions
- *(Short bullet summary of what is decided/verified right now.)*

## Files Being Edited (Soft Lock)
- *(List shared files actively being modified, or `none`.)*

## Handoff / Message For Other Modules
- **For:** *(Target slot/module or `Conductor` / `Any`)*
- **Ask / Next Action:** *(Concrete action needed next.)*
- **Read First:** *(Exact durable file paths / line ranges to inspect.)*

## Next Step (This Track)
- *(What happens next if resumed.)*
```

## 3. Optional Per-Repo `AGENTS.md` Snippet

Add this to any repository's `AGENTS.md` so every new chat or `/teamwork` swarm uses `agent-bus` automatically:

```markdown
## Multi-Agent Coordination (`agent-bus/`)
Follow the `agent-bus` skill (`~/.agents/skills/agent-bus/SKILL.md` + `CONDUCTOR.md`) using `agent-bus/BOARD.md` and `agent-bus/chat1.md`..`chatN.md` (gitignored):
- **Conductor & `/teamwork` Mode:** Stay thin (read only `BOARD.md`, sticky notes, and `<= 10`-line receipts — never raw logs or large code dumps), isolate concurrent writers (`workspace: "share"` in `/teamwork` or strict lock sequencing), enforce hard stage barriers, verify every non-trivial change with a separate read-only Verifier + real tests/gates (2-retry circuit breaker), mirror milestones to `agent-bus/` silently, and escalate only real user decisions or chosen checkpoints.
- **Sticky-note rule:** Keep every `chatN.md` `<= 60` lines and disposable; always save durable outputs in permanent repo files and link them.
- **Single-writer & reset rule:** One writer per `chatN.md`; only reset a slot (`bash ~/.agents/skills/agent-bus/scripts/init_bus.sh --reset N`) when the user explicitly requests it or starts a new task in that slot.
```
