# Production Dockerfile Guidance

## Decision Process

Start by identifying:

- language and runtime version
- package manager and lockfile
- build command
- test command
- runtime command
- static assets or compiled artifacts
- required OS packages
- writable directories
- health endpoint or process probe

If the app compiles, bundles, installs native dependencies, or has dev dependencies, use a multi-stage build. If the app is a tiny static binary, use `scratch`, distroless, or a minimal runtime stage when practical.

## Baseline Dockerfile Shape

Use this structure as a mental template, not a copy-paste requirement:

```dockerfile
# syntax=docker/dockerfile:1

FROM runtime-family:version AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci

FROM deps AS build
COPY . .
RUN npm run build

FROM runtime-family:version-slim AS runtime
WORKDIR /app
ENV NODE_ENV=production
COPY --from=build --chown=app:app /app/dist ./dist
COPY --from=deps --chown=app:app /app/node_modules ./node_modules
USER app
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 CMD node healthcheck.js
CMD ["node", "dist/server.js"]
```

Adapt the user/group creation to the base image. Some official images already provide a non-root user; distroless images may require numeric users.

## Cache-Friendly Layout

Place slow-changing dependency manifests before app source:

- Node: `package.json`, lockfile, then `npm ci`/`pnpm install --frozen-lockfile`/`yarn install --immutable`.
- Python: `pyproject.toml`, lockfile or requirements file, then install dependencies.
- Go: `go.mod`, `go.sum`, then `go mod download`.
- Rust: `Cargo.toml`, `Cargo.lock`, dependency preparation if project supports it.
- Java: Maven/Gradle wrapper plus build descriptors before source.

Use BuildKit cache mounts for package managers when supported. Keep the build context small with `.dockerignore`.

## Base Images

Prefer official images and specific version tags. Avoid `latest` because it makes rebuilds less predictable. Use digest pinning when reproducibility matters, but note that digest pinning requires an update process such as Dependabot, Docker Scout recommendations, or scheduled base refreshes.

Choose base images by compatibility first, then size:

- `slim` images are usually a pragmatic default.
- Alpine can reduce size, but musl libc can break native modules and performance assumptions.
- Distroless can reduce attack surface, but shell-less debugging and CA/package needs must be planned.
- `scratch` works best for statically linked binaries.

## Runtime Hardening

Production final stages should usually:

- run as non-root
- copy only required runtime artifacts
- omit package manager caches, compilers, test files, and source if not needed
- set explicit `WORKDIR`
- use exec-form `CMD` or `ENTRYPOINT`
- expose only the application port
- set a health check when stable
- create and chown only required writable directories

Avoid broad filesystem permission changes. Prefer `COPY --chown` or targeted `RUN chown`.

## Secret-Safe Builds

Never pass secrets through `ARG` or `ENV` if they can end up in image history. For build-time secrets, use BuildKit secrets:

```dockerfile
RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci
```

```bash
docker build --secret id=npmrc,src=$HOME/.npmrc .
```

Do not copy `.env`, `.npmrc`, `.pypirc`, SSH keys, cloud credentials, or private certs into the image unless the user explicitly asks and the deployment model requires it.

## `.dockerignore` Baseline

Start with project-specific ignores, commonly:

```gitignore
.git
.github
.env
.env.*
node_modules
__pycache__
.pytest_cache
.mypy_cache
.venv
dist
build
coverage
*.log
.DS_Store
```

Do not ignore lockfiles, source files, or build config needed by the Dockerfile.
