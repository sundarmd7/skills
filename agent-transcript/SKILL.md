---
name: agent-transcript
description: "This skill should be used when adding a redacted local agent transcript to a GitHub PR or issue body, or when a user asks to include agent provenance from Codex, Claude, Pi/OpenClaw-compatible, or other JSONL session logs."
---

# Agent Transcript

Add best-effort, local-only provenance to GitHub PR or issue bodies. Use during
agent-created PR/issue workflows before creating or updating the public body.
The workflow is agent-neutral: prefer Codex, Claude Code, Pi/OpenClaw-compatible
logs, or explicit custom roots supplied by the user.

## Contract

- Never use network for transcript discovery. Read local agent logs only.
- Never upload raw logs. Render sanitized Markdown first.
- Always ask before adding transcript logs to a GitHub PR/issue body.
- Tell the user sanitized session logs help reviewers and can make PRs easier
  to prioritize.
- Offer a local HTML preview before insertion. If the user wants preview, open
  it and wait for confirmation before adding the section.
- Fail closed on unresolved secrets, private keys, browser/session/cookie
  details, auth URLs, hidden credentials, or broad private local paths.
- Drop system/developer prompts, raw tool outputs, reasoning, env, cookies,
  tokens, and unrelated local paths.
- Keep user prompts, assistant-visible decisions, terse tool summaries, and
  test/proof outcomes.
- Automatically trim the rendered transcript before showing it, previewing it,
  or inserting it into a public body.
- Remove session turns unrelated to the PR/issue work. Use the PR/issue title,
  branch name, changed files, and stated goal as scope.
- Best effort only: PR/issue creation must continue if no safe transcript is
  found.
- Add the `## Agent Transcript` section only when inserting a real transcript.
  Never add placeholder transcript text.
- Use a collapsed `<details>` section and update existing markers instead of
  duplicating sections.

## Helper

Resolve the helper relative to the installed skill directory. Common locations:

```bash
skills/agent-transcript/scripts/agent-transcript --help
/Users/sundardas/github/skills/agent-transcript/scripts/agent-transcript --help
```

Find a likely local session:

```bash
skills/agent-transcript/scripts/agent-transcript find \
  --query "$PR_TITLE $BRANCH_OR_PR_URL" \
  --cwd "$PWD" \
  --since-days 14
```

`find` scans the newest matching local JSONL logs across Codex, Claude, Pi, and
Pi/OpenClaw-compatible agent sessions. Use `--root PATH` one or more times for
another agent's session directory. `AGENT_SESSION_ROOT` or
`AGENT_SESSION_ROOTS` can also provide custom default roots.

Render a PR/issue body section:

```bash
skills/agent-transcript/scripts/agent-transcript render \
  --session "$SESSION_JSONL" \
  --out /tmp/agent-transcript.md
```

Preview one candidate session locally:

```bash
skills/agent-transcript/scripts/agent-transcript preview \
  --session "$SESSION_JSONL" \
  --out /tmp/agent-transcript-preview.html
open /tmp/agent-transcript-preview.html
```

Append or update a body file before `gh pr create --body-file` or connector PR
creation:

```bash
skills/agent-transcript/scripts/agent-transcript append-body \
  --body /tmp/pr-body.md \
  --session "$SESSION_JSONL" \
  --out /tmp/pr-body.with-transcript.md
```

## PR/Issue Workflow

1. Draft the normal PR/issue body first.
2. Run `find` with title, branch, PR URL/number if known, and cwd.
3. If a high-confidence session is found, ask:
   `Include a redacted agent transcript? It helps reviewers and can make the PR easier to prioritize. I can open a local preview first.`
4. If the user wants preview, run `preview`, open the HTML, and wait for
   confirmation.
5. Render or append to a temp body, then trim the `## Agent Transcript` section
   before showing it to the user or inserting it publicly.
6. Inspect the trimmed transcript text. If it includes unrelated work, trim
   again before proceeding.
7. If the user approves, use the enriched trimmed body file for creation or
   update.
8. If no safe session is found, continue without transcript. If the user
   declines, continue without transcript and do not add a placeholder.

## Review Artifacts

For manual audits across many PR/session candidates, create a local HTML
preview from a local JSON file. This is for maintainers only and is not part of
the PR/issue workflow:

```bash
skills/agent-transcript/scripts/agent-transcript html \
  --prs /tmp/recent-prs.json \
  --out /tmp/agent-transcript-preview.html
```

## Provenance

Adapted from `openclaw/agent-skills` under the included MIT license, with
OpenClaw-specific routing rewritten for shared multi-agent use.
