---
name: crabbox
description: "This skill should be used when the user asks to run Crabbox, Testbox, Blacksmith, remote validation, CI-parity checks, remote Linux/macOS/Windows proof, E2E proof on a remote box, or desktop/WebVNC validation."
metadata:
  version: "2026-05-30-agent-neutral"
---

# Crabbox

Use Crabbox as the transport/orchestration surface for remote validation. The
workflow is agent-neutral: apply it in any repository that has Crabbox tooling,
a `.crabbox.yaml`, a repo wrapper such as `pnpm crabbox:run`, or an explicitly
requested remote provider.

Crabbox backends commonly include:

- brokered AWS/direct provider: `provider=aws`, lease ids like `cbx_...`,
  `syncDelegated=false`
- Blacksmith Testbox through Crabbox: `provider=blacksmith-testbox`, ids like
  `tbx_...`, `syncDelegated=true`
- local container fallback: `provider=local-container`, useful when remote
  providers are unavailable but Docker parity still matters
- static SSH targets: macOS, Windows, WSL2, or Linux hosts managed by the user

Always report the actual provider and id. Do not describe Testbox-through-
Crabbox as AWS proof, and do not describe local-container proof as remote cloud
proof.

## First Checks

- Run from the repo root.
- Read local repo instructions before remote work.
- Inspect `.crabbox.yaml`, package scripts, CI workflow names, and any
  project-specific remote-validation docs.
- Prefer a repo wrapper when present because it usually supplies the right
  ignore rules, hydration, environment, and provider defaults.
- If no repo wrapper exists, use `crabbox` directly only after checking help and
  provider availability.

Check the available CLI surfaces:

```sh
command -v crabbox || true
test -x ../crabbox/bin/crabbox && ../crabbox/bin/crabbox --version || true
pnpm crabbox:run -- --help 2>/dev/null | sed -n '1,120p' || true
crabbox --help 2>/dev/null | sed -n '1,120p' || true
```

If both PATH `crabbox` and `../crabbox/bin/crabbox` are missing, report Crabbox
as unavailable unless the user explicitly wants it installed. If installing,
prefer the documented project setup or a sibling checkout and verify the
resulting binary before claiming Crabbox proof.

## Provider Selection

Use the smallest provider that proves the user path:

- Direct brokered provider: choose when the task needs repo sync behavior,
  `--fresh-pr`, `--full-resync`, environment forwarding, capture/download
  support, provider comparison, or a persistent direct-provider lease.
- Blacksmith/Testbox: choose when the user asks for Testbox/Blacksmith or when
  the repo has a prepared CI/Testbox workflow that is the intended proof
  surface.
- Local container: choose when remote providers are blocked but a clean
  container install/test still proves useful behavior.
- Static SSH: choose when the task explicitly needs an existing macOS, Windows,
  WSL2, or Linux host.

Do not let inherited shell environment silently choose policy. Use project-
specific environment variables only when local docs or the user explicitly say
they apply to the current repo.

## Generic Commands

Repo wrapper, direct/default provider:

```sh
pnpm crabbox:run -- --timing-json --shell -- \
  "set -euo pipefail; echo CRABBOX_PHASE:install; pnpm install --frozen-lockfile; echo CRABBOX_PHASE:test; pnpm test"
```

Focused remote test:

```sh
pnpm crabbox:run -- --timing-json --shell -- \
  "set -euo pipefail; pnpm test <path-or-filter>"
```

Blacksmith Testbox through Crabbox, when the repo documents a workflow/job:

```sh
node scripts/crabbox-wrapper.mjs run \
  --provider blacksmith-testbox \
  --blacksmith-org <org> \
  --blacksmith-workflow <workflow.yml> \
  --blacksmith-job <job> \
  --blacksmith-ref <ref> \
  --timing-json \
  -- \
  CI=1 pnpm test
```

Fresh PR smoke on a direct provider:

```sh
pnpm crabbox:run -- \
  --fresh-pr <owner/repo#number> \
  --timing-json \
  --shell -- \
  "set -euo pipefail; pnpm install --frozen-lockfile; pnpm test <path-or-filter>"
```

Local container fallback:

```sh
node scripts/crabbox-wrapper.mjs run \
  --provider local-container \
  --local-container-image node:24-bookworm \
  --no-hydrate \
  --timing-json \
  --shell -- \
  "set -euo pipefail; corepack pnpm install --frozen-lockfile --store-dir .pnpm-store; pnpm test <path-or-filter>"
```

Static SSH examples:

```sh
crabbox run --provider ssh --target macos --static-host mac-host.local -- xcodebuild test
crabbox run --provider ssh --target windows --windows-mode normal --static-host win-host.local -- pwsh -NoProfile -Command "dotnet test"
crabbox run --provider ssh --target windows --windows-mode wsl2 --static-host win-host.local -- pnpm test
```

## Observability Flags

Use built-in observability before inventing ad hoc logging:

- `--preflight`: print workspace, target, SSH, tool, and runtime probes
- `--timing-json`: emit final machine-readable timing; add
  `echo CRABBOX_PHASE:<name>` in long scripts
- `--full-resync` / `--fresh-sync`: reset a stale direct-provider workdir before
  replacing a lease
- `--fresh-pr owner/repo#123`: validate an upstream PR from a clean checkout
- `--apply-local-patch`: apply local dirty patch on top of `--fresh-pr`
- `--script <file>` / `--script-stdin`: upload and run a multi-line script on
  direct providers
- `--capture-stdout`, `--capture-stderr`, `--capture-on-fail`: collect direct-
  provider logs/artifacts; treat captured files as secret-bearing until reviewed
- `--keep-on-failure`: keep a failed one-shot lease alive for debugging
- `--results-auto` or `--junit <path>`: collect result summaries where supported

Do not pass direct-provider-only sync, capture, or script flags to delegated
providers unless Crabbox help says they are supported.

## Secret Handling

- Prefer the repo's documented secret workflow.
- Copy only the exact needed key into the remote process environment for that
  one command.
- Do not print secrets, sync them as repo files, or leave them in remote shell
  history/logs.
- If no secret-safe injection path is available, say true live-provider auth is
  blocked instead of silently using a fake key.
- When reporting proof, include key presence/source/shape only, never values.

## Efficient E2E Verification

Use the smallest remote lane that proves the reported user path, not just the
touched code:

1. Reproduce or capture the pre-fix symptom from the user-facing entrypoint when
   feasible.
2. Patch locally and run narrow local tests for edit speed.
3. Run one Crabbox E2E command that starts from the user-facing entrypoint:
   package install, Docker setup, onboarding, channel add, gateway start, CLI
   command, browser action, or agent turn as appropriate.
4. Record proof as provider/id, command, environment shape, redacted secret
   source, and key success/failure output.

Use existing E2E scripts and helper assertions before writing ad hoc shell.
Prefer `--script <file>` or `--script-stdin` for multi-line remote commands on
direct SSH providers.

## Reuse And Cleanup

For most Crabbox calls, one-shot is enough. Use reuse only when several commands
must share built images, installed packages, warmed caches, or live state.

Reuse an existing lease:

```sh
pnpm crabbox:run -- --id <cbx_id-or-slug> --no-sync --timing-json --shell -- "pnpm test <path>"
```

Stop boxes created by this task before handoff unless intentionally kept:

```sh
pnpm crabbox:stop -- <id-or-slug>
blacksmith testbox stop --id <tbx_id>
crabbox list --provider aws
blacksmith testbox list --all
```

## Desktop And WebVNC

Prefer WebVNC for human inspection because the browser portal can preload the
lease VNC password and avoid native VNC copy/paste issues. Use native VNC only
when WebVNC is unavailable or explicitly requested.

Common desktop flow:

```sh
crabbox warmup --provider hetzner --desktop --browser --class standard --idle-timeout 60m --ttl 240m
crabbox desktop launch --provider hetzner --id <cbx_id-or-slug> --browser --url https://example.com --webvnc --open --take-control
```

Useful WebVNC commands:

```sh
crabbox webvnc --provider hetzner --id <cbx_id-or-slug> --open --take-control
crabbox desktop doctor --provider hetzner --id <cbx_id-or-slug>
crabbox desktop click --provider hetzner --id <cbx_id-or-slug> --x 640 --y 420
crabbox desktop paste --provider hetzner --id <cbx_id-or-slug> --text "user@example.com"
crabbox artifacts collect --id <cbx_id-or-slug> --all --output artifacts/<slug>
crabbox artifacts publish --dir artifacts/<slug> --pr <number>
```

Never push screenshots, videos, or proof assets to the product repo unless the
repo explicitly wants those artifacts versioned.

## Failure Triage

First decide whether the failure is Crabbox itself, provider auth/capacity,
repo hydration, sync, remote toolchain setup, or the test command.

Fast checks:

```sh
command -v crabbox
crabbox --version
crabbox doctor
crabbox config show
crabbox whoami
pnpm crabbox:run -- --help | sed -n '1,140p'
command -v blacksmith && blacksmith --version && blacksmith testbox list --all
```

Common actions:

- Missing/old provider: update or use the repo-documented Crabbox binary before
  falling back.
- Bad config/auth: inspect `.crabbox.yaml`, `crabbox config show`, and
  `crabbox whoami`; avoid asking for raw cloud keys when broker login is the
  documented path.
- Stale sync: retry once with `--full-resync`.
- Ambiguous cleanup: list direct-provider and Testbox leases and stop only boxes
  created by this task.
- Testbox queued/capacity pressure: do not retry repeatedly. Use the direct
  provider fallback if acceptable, or report the Testbox blocker if Testbox
  proof was explicitly requested.

## Final Report

Report:

- provider and id (`cbx_...`, `tbx_...`, or local-container id)
- exact command or wrapper used
- branch/commit or dirty-patch state tested
- environment shape and redacted secret handling, if relevant
- key output proving success or the precise blocker
- whether any leases were left running

## Provenance

Adapted from `openclaw/agent-skills` under the included MIT license, with
OpenClaw-specific defaults and environment names rewritten into project-neutral
Crabbox guidance.
