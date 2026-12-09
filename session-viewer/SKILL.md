---
name: session-viewer
description: "This skill should be used when the user asks to view, export, inspect, render, open, or share an agent session transcript from Codex, Claude Code, Pi/OpenClaw-compatible, or generic JSONL logs as searchable single-file HTML."
---

# Session Viewer

Render agent session JSONL as searchable single-file HTML. Use for Codex,
Claude Code, Pi/OpenClaw-compatible logs, or unknown JSONL logs where a browser
viewer is helpful.

## Commands

When the session path is unknown and the `agent-transcript` skill is available,
use it first to find likely JSONL sessions:

```bash
skills/agent-transcript/scripts/agent-transcript find \
  --query "$USER_GOAL_OR_TITLE $BRANCH_OR_URL" \
  --cwd "$PWD" \
  --since-days 14
```

For another agent runtime, pass explicit roots:

```bash
skills/agent-transcript/scripts/agent-transcript find \
  --query "$USER_GOAL_OR_TITLE" \
  --root "$AGENT_LOG_DIR" \
  --since-days 14
```

Pick the highest-confidence `file` result, then render it with
`session-viewer`.

From a repo or shared skills checkout that has this skill:

```bash
node skills/session-viewer/scripts/session-viewer.ts <session.jsonl> --out /tmp/session.html --open
```

On this machine, the shared checkout path is:

```bash
node /Users/sundardas/github/skills/session-viewer/scripts/session-viewer.ts <session.jsonl> --out /tmp/session.html --open
```

Useful modes:

```bash
node skills/session-viewer/scripts/session-viewer.ts <session.jsonl> --out session.html
node skills/session-viewer/scripts/session-viewer.ts <session.jsonl> --raw --out session.html
node skills/session-viewer/scripts/session-viewer.ts --blank --out viewer.html --open
```

Defaults:

- detect `codex`, `claude`, `pi-openclaw`, or `unknown`
- embed normalized session data into one HTML file
- keep tool input/output text in the DOM so browser search can find it
- use `--raw` to embed original JSONL and let the browser parse it
- use `--blank` to create a reusable file-picker viewer

## Where Sessions Live

Codex:

```bash
find "${CODEX_HOME:-$HOME/.codex}/sessions" -name 'rollout-*.jsonl' -type f | sort
ls -t "${CODEX_HOME:-$HOME/.codex}"/sessions/*/*/*/rollout-*.jsonl | head
```

Claude Code:

```bash
find "$HOME/.claude/projects" -name '*.jsonl' -type f | sort
ls -t "$HOME/.claude/projects"/**/*.jsonl | head
```

Pi or Pi/OpenClaw-compatible agents:

```bash
find "${PI_HOME:-$HOME/.pi}/agent/sessions" -name '*.jsonl' -type f | sort
find "${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/agents" -path '*/sessions/*.jsonl' -type f | sort
```

Other agents:

```bash
find "$AGENT_LOG_DIR" -name '*.jsonl' -type f | sort
AGENT_SESSION_ROOT="$AGENT_LOG_DIR" skills/agent-transcript/scripts/agent-transcript find --query "$QUERY"
AGENT_SESSION_ROOTS="$DIR1:$DIR2" skills/agent-transcript/scripts/agent-transcript find --query "$QUERY"
```

Some agent installs keep exported JSON/JSONL under project-specific cache
folders. Prefer the newest JSONL with the target repo path in its parent folder.

## Development

Scripts are native Node TypeScript. Keep them erasable:

- ok: types, interfaces, unions, `satisfies`
- avoid: enums, namespaces, decorators, parameter properties
- no tsconfig path aliases; use relative imports

Importer ownership:

- `scripts/importers/codex.ts`: Codex rollout JSONL
- `scripts/importers/claude.ts`: Claude Code JSONL
- `scripts/importers/pi-openclaw.ts`: Pi/OpenClaw-compatible session JSONL

Validate:

```bash
node --test skills/session-viewer/scripts/session-viewer.test.ts
```

## Provenance

Adapted from `openclaw/agent-skills` under the included MIT license, with
OpenClaw-specific wording rewritten for shared multi-agent use while preserving
Pi/OpenClaw-compatible parsing support.
