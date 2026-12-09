#!/usr/bin/env bash
# Initialize, expand, or reset gitignored sticky-note agent-bus/ slots in the current repo.
# Usage:
#   init_bus.sh [num_slots]    # Default: 5 slots (safe to re-run with a larger number to add slots)
#   init_bus.sh --reset <N>    # Reset agent-bus/chat<N>.md and its row in BOARD.md to idle

set -euo pipefail

BUS_DIR="agent-bus"

write_slot() {
  local n="$1"
  cat > "${BUS_DIR}/chat${n}.md" <<EOF
# Chat ${n} (\`⌘${n}\`) — Sticky Note
- **Topic:** *(unassigned)*
- **Status:** \`idle\` <!-- idle | in_progress | blocked | ready_for_handoff -->
- **Last Updated:** —

## Goal
*(1–2 sentences on what this track/module is designing or building.)*

## Durable Outputs (Safe When This Slot Is Cleared)
- *(Paths to permanent repo files created/updated so clearing this slot never loses work.)*

## Current State & Key Decisions
- *(Short bullet summary of what is decided/verified right now.)*

## Files Being Edited (Soft Lock)
- *(List shared files actively being modified, or \`none\`.)*

## Handoff / Message For Other Modules
- **For:** *(Target slot/module or \`Conductor\` / \`Any\`)*
- **Ask / Next Action:** *(Concrete action needed next.)*
- **Read First:** *(Exact durable file paths / line ranges to inspect.)*

## Next Step (This Track)
- *(What happens next if resumed.)*
EOF
}

write_board() {
  local count="$1"
  cat > "${BUS_DIR}/BOARD.md" <<'EOF'
# Agent Bus — Active Board

Lightweight coordination board for Conductor Mode (1 chat + isolated specialists) and Parallel-Tab Mode (`chat1.md`..`chatN.md`).
- **Sticky-note rule:** Never store durable specs/research *only* inside `chatN.md` — save them in real repo files (`docs/`, `research/`, `plans/`, etc.) and link them here.
- **Single-writer rule:** One writer per `chatN.md` (overwritten in place, `<= 60` lines) and its own row below. Treat all other `chatN.md` files as **read-only**.
- **Soft locks:** Check `Files Being Edited` before touching shared files.
- **Reset rule:** Only clear a `chatN.md` when the user asks to clear it or starts a new task in that slot.

| Slot | Current Topic | Status | Files Being Edited (Soft Lock) | Handoff / Ready For | File |
|---|---|---|---|---|---|
EOF
  for i in $(seq 1 "$count"); do
    echo "| Chat ${i} (\`⌘${i}\`) | *(empty)* | \`idle\` | — | — | \`agent-bus/chat${i}.md\` |" >> "${BUS_DIR}/BOARD.md"
  done
}

ensure_board_row() {
  local slot="$1"
  local board="${BUS_DIR}/BOARD.md"
  if [ -f "$board" ] && ! grep -qE "^\| Chat ${slot} " "$board"; then
    echo "| Chat ${slot} (\`⌘${slot}\`) | *(empty)* | \`idle\` | — | — | \`agent-bus/chat${slot}.md\` |" >> "$board"
    echo "Appended Chat ${slot} row to ${board}"
  fi
}

ensure_gitignore() {
  if [ -f ".gitignore" ]; then
    if ! grep -qxF "agent-bus/" ".gitignore"; then
      printf '\nagent-bus/\n' >> ".gitignore"
      echo "Added agent-bus/ to .gitignore"
    fi
  else
    printf 'agent-bus/\n' > ".gitignore"
    echo "Created .gitignore with agent-bus/"
  fi
}

if [ "${1:-}" = "--reset" ]; then
  slot="${2:-}"
  if ! [[ "$slot" =~ ^[0-9]+$ ]]; then
    echo "Usage: $0 --reset <slot-number>" >&2
    exit 1
  fi
  mkdir -p "$BUS_DIR"
  write_slot "$slot"
  if [ -f "${BUS_DIR}/BOARD.md" ]; then
    python3 - "$slot" "${BUS_DIR}/BOARD.md" <<'PY'
import re, sys
slot, path = sys.argv[1], sys.argv[2]
text = open(path, encoding="utf-8").read()
new_row = f"| Chat {slot} (`⌘{slot}`) | *(empty)* | `idle` | — | — | `agent-bus/chat{slot}.md` |"
pattern = re.compile(rf"^\| Chat {re.escape(slot)} .*?$", re.MULTILINE)
if pattern.search(text):
    text = pattern.sub(new_row, text, count=1)
else:
    text = text.rstrip("\n") + "\n" + new_row + "\n"
open(path, "w", encoding="utf-8").write(text)
PY
  fi
  echo "Reset ${BUS_DIR}/chat${slot}.md and BOARD.md row ${slot}."
  exit 0
fi

SLOTS="${1:-5}"
if ! [[ "$SLOTS" =~ ^[0-9]+$ ]] || [ "$SLOTS" -lt 1 ]; then
  echo "Usage: $0 [num_slots]" >&2
  exit 1
fi

mkdir -p "$BUS_DIR"
if [ ! -f "${BUS_DIR}/BOARD.md" ]; then
  write_board "$SLOTS"
  echo "Created ${BUS_DIR}/BOARD.md (${SLOTS} slots)"
fi

for i in $(seq 1 "$SLOTS"); do
  if [ ! -f "${BUS_DIR}/chat${i}.md" ]; then
    write_slot "$i"
    echo "Created ${BUS_DIR}/chat${i}.md"
  fi
  ensure_board_row "$i"
done

ensure_gitignore
echo "agent-bus ready in $(pwd)/${BUS_DIR}"
