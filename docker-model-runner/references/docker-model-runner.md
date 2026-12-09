# Docker Model Runner Reference

Verified against Docker Docs on 2026-04-24.

Official sources:
- https://docs.docker.com/reference/cli/docker/model/skills/
- https://docs.docker.com/reference/cli/docker/model/
- https://docs.docker.com/reference/cli/docker/model/run/
- https://docs.docker.com/ai/model-runner/get-started/
- https://docs.docker.com/ai/model-runner/api-reference/

## Official Skill Installer

`docker model skills` installs Docker Model Runner configuration files for AI coding assistants.

Targets:
- `--codex`: install to `~/.codex/skills`
- `--claude`: install to `~/.claude/skills`
- `--opencode`: install to `~/.config/opencode/skills`
- `--dest <path>`: install to a custom directory
- `--force`: overwrite existing skills without prompting

Examples:

```bash
docker model skills --codex
docker model skills --codex --claude
docker model skills --dest /path/to/skills
```

Local note for this machine on 2026-04-24: Docker CLI `29.1.2` with Docker Model Runner `v1.0.2` exposes `docker model`, but not `docker model skills`. A manual Codex skill was installed instead.

## Enable Docker Model Runner

Docker Desktop:
- Open Settings, then AI.
- Enable Docker Model Runner.
- Optionally enable host-side TCP support and choose a port for host-process API access.
- Configure CORS origins only for local web apps that need browser access.

Docker Engine:
- Install the `docker-model-plugin` package for the distribution.
- Verify with `docker model version` and a small model run.
- TCP support defaults to port `12434` for Docker Engine.

If Docker cannot find the `model` plugin on macOS, Docker docs describe linking Docker Desktop's `docker-model` plugin into `~/.docker/cli-plugins/`. Check paths first; do not blindly overwrite existing plugins.

## Common CLI Commands

Diagnostics:

```bash
docker --version
docker model version
docker model --help
docker model status
docker model logs
docker model requests
```

Pulling and running:

```bash
docker model pull ai/smollm2:360M-Q4_K_M
docker model pull hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF
docker model run ai/smollm2 "Hi"
docker model run ai/smollm2
docker model run --detach ai/smollm2
```

Management:

```bash
docker model list
docker model ps
docker model df
docker model inspect <model>
docker model rm <model>
docker model unload <model>
```

Publishing/package workflows:

```bash
docker model tag ai/smollm2 myorg/smollm2
docker model push myorg/smollm2
docker model package --gguf "$(pwd)/model.gguf" --push myorg/model-name:tag
```

## API Base URLs

Docker Desktop:
- Containers: `http://model-runner.docker.internal`
- Host processes with TCP enabled: `http://localhost:12434`

Docker Engine:
- Host processes: `http://localhost:12434`
- Containers: `http://172.17.0.1:12434`
- Compose fallback: add `extra_hosts: ["model-runner.docker.internal:host-gateway"]` and use `http://model-runner.docker.internal:12434/`.

Third-party clients:
- OpenAI SDK base URL: `http://localhost:12434/engines/v1`
- Anthropic-compatible base URL: `http://localhost:12434`
- Ollama-compatible base URL: `http://localhost:12434`

## API Endpoints

OpenAI-compatible:
- `GET /engines/v1/models`
- `GET /engines/v1/models/{namespace}/{name}`
- `POST /engines/v1/chat/completions`
- `POST /engines/v1/completions`
- `POST /engines/v1/embeddings`

Anthropic-compatible:
- `POST /anthropic/v1/messages`
- `POST /anthropic/v1/messages/count_tokens`

Ollama-compatible:
- `GET /api/tags`
- `POST /api/show`
- `POST /api/chat`
- `POST /api/generate`
- `POST /api/embeddings`

Native DMR management:
- `POST /models/create`
- `GET /models`
- `GET /models/{namespace}/{name}`
- `DELETE /models/{namespace}/{name}`

## Curl Smoke Test

```bash
curl http://localhost:12434/engines/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ai/smollm2",
    "messages": [
      {"role": "system", "content": "You are a concise assistant."},
      {"role": "user", "content": "Say hello from Docker Model Runner."}
    ]
  }'
```

## SDK Configuration Pattern

Use an arbitrary API key only when a client library requires one:

```js
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:12434/engines/v1",
  apiKey: "unused",
});
```

## Operational Caveats

- Model pulls can be large and slow; choose small models for checks.
- DMR loads models on demand when they are locally available.
- The default inactivity timeout may unload models after idle periods.
- DMR ignores OpenAI `Authorization` headers, so do not treat the local endpoint as authenticated.
- Bind to localhost by default; avoid LAN exposure unless explicitly required.
- Use narrow CORS origins for browser apps.
