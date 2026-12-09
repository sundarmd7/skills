---
name: docker-model-runner
description: This skill should be used when the user asks to use Docker Model Runner, docker model commands, local AI model inference with Docker, OpenAI-compatible local model APIs, Docker-hosted LLMs, pulling or running Docker AI models, or installing Docker Model Runner skills for Codex, Claude Code, or OpenCode.
---

# Docker Model Runner

## Overview

Use Docker Model Runner (DMR) to run, manage, and integrate local AI models through Docker. Prefer this skill for `docker model` workflows, local OpenAI/Anthropic/Ollama-compatible endpoints, and assistant skill installation through Docker's `docker model skills` command.

For details beyond this quick workflow, read `references/docker-model-runner.md`.

## First Checks

Start with non-destructive environment checks before changing Docker state:

```bash
docker --version
docker model version
docker model --help
docker model status
```

If `docker model` is missing, diagnose Docker Desktop/Engine setup before suggesting model commands. If `docker model skills` is missing, do not claim the official installer ran; local Docker Model Runner plugins can lag the public docs.

## Install Or Update Assistant Skills

When asked to install Docker's official assistant skills, prefer the official Docker CLI command if it exists:

```bash
docker model skills --codex
```

Use multiple targets only when requested:

```bash
docker model skills --codex --claude --opencode
```

Use `--dest <path>` for a custom skills directory. Use `--force` only when the user explicitly asks to overwrite existing skills or when replacing a skill created in the same task.

If the local CLI lacks `docker model skills`, create or update a Codex skill manually under `$CODEX_HOME/skills` (default `~/.codex/skills`) and explain that the installed Docker plugin does not expose the public-docs installer yet.

## Enable And Run Models

For Docker Desktop, verify Model Runner is enabled in Docker Desktop settings under the AI section. Enable host-side TCP support only when host processes need API access at `localhost:12434`.

For Docker Engine, install/start Model Runner using the platform package or runner commands described in Docker docs, then verify with `docker model status`.

Use small models for smoke tests unless the user requests a larger model:

```bash
docker model pull ai/smollm2:360M-Q4_K_M
docker model run ai/smollm2 "Hi"
docker model run --detach ai/smollm2
```

Use management commands as needed:

```bash
docker model list
docker model ps
docker model logs
docker model requests
docker model rm <model>
```

## API Integration

For OpenAI-compatible clients from the host, use:

```text
http://localhost:12434/engines/v1
```

From containers on Docker Desktop, use `http://model-runner.docker.internal`. For Docker Engine containers, use `http://172.17.0.1:12434` or add `model-runner.docker.internal:host-gateway` through Compose `extra_hosts` when the bridge address is not reachable.

Use `Authorization` headers only to satisfy SDK requirements; DMR does not require an API key for local requests. Keep endpoints bound to localhost unless the user explicitly requests network exposure.

## Safety

Treat model pulls as network and disk-heavy operations. Confirm before pulling large models or purging/removing local models. Do not enable web search, remote exposure, or broad CORS origins unless the user asks and the security tradeoff is explicit.
