# Sources And Baseline

Verified on 2026-04-24.

## Upstream Agent Skill Seed

- GitHub `awesome-copilot` repository: https://github.com/github/awesome-copilot
- Skill: https://github.com/github/awesome-copilot/tree/main/skills/multi-stage-dockerfile
- Raw skill: https://raw.githubusercontent.com/github/awesome-copilot/main/skills/multi-stage-dockerfile/SKILL.md
- CI/CD instruction: https://raw.githubusercontent.com/github/awesome-copilot/main/instructions/github-actions-ci-cd-best-practices.instructions.md

The upstream `multi-stage-dockerfile` skill is intentionally small and focused. This local skill expands it for Codex with Docker Compose, CLI validation, CI/CD pipelines, SBOM/provenance, scanning, and runtime security.

## Docker Documentation

- Dockerfile best practices: https://docs.docker.com/build/building/best-practices/
- Multi-stage builds: https://docs.docker.com/build/building/multi-stage/
- Optimize cache usage: https://docs.docker.com/build/cache/optimize/
- Docker Build with GitHub Actions: https://docs.docker.com/build/ci/github-actions/
- GitHub Actions cache backend: https://docs.docker.com/build/cache/backends/gha/
- Use Compose in production: https://docs.docker.com/compose/how-tos/production/
- Compose environment variable best practices: https://docs.docker.com/compose/how-tos/environment-variables/best-practices/
- Docker Scout CI integration: https://docs.docker.com/scout/integrations/ci/
- Docker Scout overview: https://docs.docker.com/scout/

## Review Principle

Prefer official Docker and GitHub Actions documentation for current syntax. If writing CI/CD or security-sensitive guidance, verify current action versions, supported scanner options, and registry behavior before implementing.
