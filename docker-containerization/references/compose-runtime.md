# Docker Compose And Runtime Guidance

## When To Use Compose

Use Compose for local development, integration tests, dependent services, and simple app stacks. For production, Compose is acceptable only when it matches the user's deployment environment. Otherwise, generate Compose for local/test use and leave deployment-specific notes for Kubernetes, ECS, Nomad, Swarm, or platform-specific services.

## File Strategy

Use a layered file strategy:

- `compose.yaml`: shared service graph, networks, ports, health checks, named volumes.
- `compose.override.yaml`: local-only bind mounts, dev commands, watch, debug ports.
- `compose.production.yaml`: immutable image references, restart policy, resource constraints, logging, secrets, and no source-code bind mounts.

Production command pattern:

```bash
docker compose -f compose.yaml -f compose.production.yaml up -d
```

## Service Design

For each service, define:

- `image` for prebuilt production images, or `build` for local/development builds.
- `ports` only for services that need host exposure.
- `expose` or internal networking for service-to-service only traffic.
- `healthcheck` with a realistic command and retries.
- `depends_on` with health conditions when Compose version and target environment support it.
- explicit named volumes for durable state.
- restart policy for long-running production services.

## Health And Readiness

`depends_on` controls startup order, not full application readiness in all cases. Add application retries for databases and external services. Prefer app-level readiness endpoints over fragile shell checks.

Examples:

```yaml
healthcheck:
  test: ["CMD", "curl", "-fsS", "http://localhost:3000/health"]
  interval: 30s
  timeout: 3s
  retries: 3
  start_period: 20s
```

For images without shell tools, prefer app-provided healthcheck binaries or avoid adding curl solely for health checks if it bloats a hardened runtime image.

## Environment And Secrets

Use environment variables for non-secret configuration. Use secrets for sensitive values where supported by the deployment target.

Avoid committing real `.env` files. Commit `.env.example` with placeholder names only.

For local development:

```yaml
env_file:
  - .env.local
```

For production, prefer platform secrets or Docker secrets rather than `.env` files on disk.

## Production Runtime Defaults

Use these when applicable:

```yaml
restart: unless-stopped
read_only: true
tmpfs:
  - /tmp
cap_drop:
  - ALL
security_opt:
  - no-new-privileges:true
```

Only add `read_only`, `cap_drop`, or `no-new-privileges` after checking that the app does not require writes or Linux capabilities. Add targeted writable tmpfs or volumes for required paths.

## Anti-Patterns

Avoid in production Compose files:

- bind mounting the application source
- `privileged: true`
- `network_mode: host` without a specific reason
- publishing database ports publicly by default
- storing passwords directly in YAML
- relying on `latest` image tags
- using container names unless required; they reduce scaling flexibility
