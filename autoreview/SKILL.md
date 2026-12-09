---
name: autoreview
description: "This skill should be used when the user asks for autoreview, Codex review, Claude review, second-model review, review closeout, PR review, or a structured final code-review pass across any local repository."
---

# Auto Review

Run the bundled structured review helper as a closeout check. This is a local
code-review workflow, not product-specific approval routing. Codex review is
the default when no engine is set; switch engines only when the user requests a
specific reviewer or the current environment lacks the default reviewer.

Use when:

- the user asks for Codex review, Claude review, autoreview, second-model
  review, or review closeout
- non-trivial code edits were made and a final review pass is useful
- reviewing a local branch, PR branch, committed change, or dirty patch after
  fixes

## Contract

- Treat review output as advisory. Never blindly apply it.
- Verify every finding by reading the real code path and adjacent files.
- Read dependency docs/source/types when the finding depends on external
  behavior.
- Reject unrealistic edge cases, speculative risks, broad rewrites, and fixes
  that over-complicate the codebase.
- Prefer small fixes at the right ownership boundary; no refactor unless it
  clearly improves the bug class.
- Keep going until structured review returns no accepted/actionable findings,
  or until a remaining finding is consciously rejected with a short reason.
- If a review-triggered fix changes code, rerun focused tests and rerun the
  structured review helper.
- Never switch or override a user-requested review engine/model. If the review
  hits model capacity, retry the same command a few times with the same
  engine/model.
- Be patient with large bundles. Structured review can take up to 30 minutes
  while the model call is active.
- Treat heartbeat lines like `review still running: ... elapsed=... pid=...`
  as healthy progress. Let the helper continue while heartbeats advance.
- Do not invoke built-in nested reviewers or reviewer panels from inside the
  review. The helper builds one bundle, calls selected engine(s), validates one
  structured result, and stops.
- Stop when the helper exits 0 with no accepted/actionable findings. Do not run
  another review just to get nicer wording.
- Multi-reviewer panels are opt-in only. Use them when explicitly requested or
  when risk justifies the extra spend; still verify every accepted finding.
- Do not push just to review. Push only when the user requested push, ship, or
  PR update.

## Pick Target

Dirty local work:

```bash
<autoreview-helper> --mode local
```

Use this only when the patch is actually unstaged, staged, or untracked in the
current checkout. `--mode uncommitted` is accepted as an alias for `--mode
local`.

Branch/PR work:

```bash
<autoreview-helper> --mode branch --base origin/main
```

If an open PR exists, use its actual base:

```bash
base=$(gh pr view --json baseRefName --jq .baseRefName)
<autoreview-helper> --mode branch --base "origin/$base"
```

Committed single change:

```bash
<autoreview-helper> --mode commit --commit HEAD
```

Use commit review for already-landed or already-pushed work on `main`. Reviewing
clean `main` against `origin/main` is usually an empty diff after push.

Optional review context is first-class:

```bash
<autoreview-helper> --mode branch --base origin/main --prompt-file /tmp/review-notes.md --dataset /tmp/evidence.json
```

## Parallel Closeout

Format first if formatting can change line locations. Then tests and review can
run in parallel:

```bash
scripts/autoreview --parallel-tests "<focused test command>"
```

Tradeoff: tests may force code changes that stale the review. If tests or
review lead to edits, rerun affected tests and rerun review until no
accepted/actionable findings remain.

## Review Panels

Run multiple reviewers against one frozen bundle:

```bash
<autoreview-helper> --reviewers codex,claude
```

`--panel` is shorthand for Codex plus Claude unless `--engine` changes the first
reviewer:

```bash
<autoreview-helper> --panel
```

Set reviewer models and thinking/effort explicitly:

```bash
<autoreview-helper> --reviewers codex,claude --model codex=gpt-5.1 --thinking codex=high --model claude=sonnet --thinking claude=max
```

Codex maps thinking to `model_reasoning_effort` and accepts `low`, `medium`,
`high`, or `xhigh`. Claude maps thinking to `--effort` and also accepts `max`.

## Helper

Resolve the helper relative to the installed skill directory. Common locations:

```bash
skills/autoreview/scripts/autoreview --help
/Users/sundardas/github/skills/autoreview/scripts/autoreview --help
~/.codex/skills/autoreview/scripts/autoreview --help
```

On native Windows, invoke the extensionless Python helper through Python:

```powershell
python skills\autoreview\scripts\autoreview --help
```

The smoke harness has thin shell wrappers over a shared Python implementation:

```bash
skills/autoreview/scripts/test-review-harness --fixture benign --engine codex
```

```powershell
skills\autoreview\scripts\test-review-harness.ps1 -Fixture benign -Engine codex
```

The helper:

- chooses dirty local changes first in `--mode auto`
- accepts `--mode uncommitted` as an alias for `--mode local`
- otherwise uses current PR base if `gh pr view` works
- otherwise uses `origin/main` for non-main branches
- supports `--engine codex`, `claude`, `droid`, and `copilot`
- defaults to `AUTOREVIEW_ENGINE` or `codex`
- resolves bare `git`, `gh`, reviewer, and shell commands from absolute `PATH`
  entries only, never from the reviewed checkout
- supports `--mode commit --commit <ref>` for already-committed work
- supports `--dry-run`, `--parallel-tests`, `--parallel-tests-shell`,
  `--prompt`, `--prompt-file`, `--dataset`, `--no-tools`, `--no-web-search`,
  `--stream-engine-output`, and commit refs
- supports opt-in review panels with `--panel` / `--reviewers`, plus
  per-engine `--model` and `--thinking`
- allows read-only tools and web search where the selected CLI supports them
- prints `autoreview clean: no accepted/actionable findings reported` when the
  selected review command exits 0
- exits nonzero when accepted/actionable findings are present

## Final Report

Include:

- review command used
- tests/proof run
- findings accepted/rejected, briefly why
- the clean review result from the final helper run, or why a remaining finding
  was consciously rejected

Do not run another review solely to improve the final report wording.

## Provenance

Adapted from `openclaw/agent-skills` under the included MIT license, with
OpenClaw-specific helper paths and project references rewritten for shared
multi-agent use.
