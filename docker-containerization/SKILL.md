---
name: docker-containerization
description: This skill should be used when the user asks to dockerize, containerize, write or review Dockerfiles, create Docker Compose files, harden container images, optimize Docker build cache, configure docker buildx, publish images to registries, add Docker Scout or Trivy scanning, create container CI/CD pipelines, or debug production container builds and runtime configuration.
---

# Docker Containerization

## Overview

Use this skill to design, implement, review, or debug production-grade Docker containerization and container CI/CD. It covers Dockerfiles, `.dockerignore`, Docker Compose, Docker CLI workflows, image hardening, registry publishing, SBOM/provenance, and GitHub Actions pipelines.

This skill adapts the popular `github/awesome-copilot` `multi-stage-dockerfile` skill as a seed, then expands it with current Docker docs and CI/CD/security practices.

## Default Workflow

1. Inspect the project before writing Docker files.
2. Identify the runtime, package manager, build command, test command, exposed port, health endpoint, persistent write paths, required environment variables, and deployment target.
3. Choose a production pattern: single runtime image, multi-stage build, Compose app stack, or CI/CD image pipeline.
4. Create the smallest useful artifact set: `Dockerfile`, `.dockerignore`, optional `compose.yaml`, optional `compose.production.yaml`, and optional `.github/workflows/container.yml`.
5. Validate locally with Docker CLI commands and explain any commands that could pull large images or publish remotely before running them.
6. Add image security checks when building for production: non-root runtime, minimal final image, secret-safe builds, SBOM/provenance where supported, and CVE scanning.

## Reference Routing

Read only the references needed for the task:

- `references/dockerfile-production.md`: Dockerfile design, multi-stage builds, cache layout, runtime hardening, language patterns.
- `references/compose-runtime.md`: Docker Compose files, dev/prod overrides, health checks, environment handling, volumes, services.
- `references/ci-cd-container-pipelines.md`: GitHub Actions, Buildx, registry publishing, tags, cache, SBOM/provenance, deployment gates.
- `references/security-supply-chain.md`: Image hardening, secrets, scanners, SBOMs, provenance, signing, runtime restrictions.
- `references/sources.md`: Source baseline and upstream links used to build this skill.

Use `scripts/audit_containerization.sh` for a read-only first pass on Dockerfiles, Compose files, and GitHub Actions workflows:

```bash
/Users/sundardas/github/skills/docker-containerization/scripts/audit_containerization.sh .
```

## Dockerfile Standards

Prefer multi-stage builds for production images. Use named stages such as `deps`, `build`, `test`, and `runtime`. Copy only runtime artifacts into the final stage.

Require these defaults unless the project context clearly argues otherwise:

- Add `# syntax=docker/dockerfile:1` at the top.
- Pin base images to explicit version tags; avoid `latest`.
- Use official, slim, distroless, Alpine, or hardened base images only when compatible with the app.
- Put dependency lockfiles before app source in `COPY` order to preserve cache.
- Keep build tools, package managers, test assets, and source maps out of the final image unless required.
- Run as a non-root user in the final stage.
- Prefer exec-form `CMD` or `ENTRYPOINT` for signal handling.
- Add `HEALTHCHECK` when there is a stable health endpoint or process-level probe.
- Use `.dockerignore` to exclude `.git`, dependencies, build outputs, local env files, caches, logs, and test-only artifacts.

Avoid these patterns in production:

- `FROM ...:latest`
- copying the whole repository before installing dependencies
- baking `.env`, private keys, tokens, cloud credentials, or SSH material into the image
- `chmod -R 777`
- running as root without a specific reason
- installing packages without cleanup in the same layer
- using shell-form commands when PID 1 signal handling matters

## Compose Standards

Use Compose for local development, test dependencies, small deployments, or app stacks where the user explicitly wants Compose. Do not imply that Compose replaces an orchestrator for all production needs.

Prefer:

- `compose.yaml` for shared service topology.
- `compose.override.yaml` or profiles for local dev-only bind mounts and watch behavior.
- `compose.production.yaml` for production overrides such as image tags, restart policy, resource limits, logging, secrets, and no source bind mounts.
- service `healthcheck` entries for databases, APIs, workers, and dependencies.
- explicit named volumes for durable state.
- Docker secrets or orchestrator secrets for sensitive values.

Never treat `depends_on` alone as readiness. Use health checks, retries, or application-level connection backoff.

## CI/CD Standards

For GitHub Actions container pipelines, prefer:

- `permissions: contents: read` by default; add `packages: write`, `id-token: write`, or `security-events: write` only when required.
- `docker/setup-buildx-action` for Buildx.
- `docker/login-action` only for publish jobs and only with secrets/OIDC as appropriate.
- `docker/metadata-action` for tags and labels.
- `docker/build-push-action` with GitHub Actions cache, `sbom: true`, and `provenance: true` when publishing production images.
- tests before push, or a separate test target/image that must pass before publishing.
- scanning with Docker Scout, Trivy, or the user's standard scanner.
- immutable deploy references by digest, not mutable tags, when production deployment consumes an image.

If adding deployment, make the deployment gate explicit: branch/tag filter, environment protection, approvals if needed, and rollback path.

## Validation Checklist

Run what is safe and relevant:

```bash
docker build --target runtime -t app:test .
docker run --rm -p 8080:8080 app:test
docker compose config
docker compose up --build
docker scout cves app:test
trivy image app:test
```

Do not run commands that publish, deploy, purge, delete images, prune volumes, or pull large images without explicit user approval.

## Output Requirements

When completing containerization work, report:

- files created or changed
- image build command
- runtime command or Compose command
- required environment variables without secret values
- ports and health checks
- security posture and remaining risks
- validation commands run and results
