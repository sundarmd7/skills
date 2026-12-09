# Container CI/CD Pipeline Guidance

## Pipeline Shape

A production container pipeline should generally run:

1. checkout
2. dependency install or test setup
3. lint/type/unit/integration tests
4. Docker build with Buildx
5. optional test target or container smoke test
6. tag and label generation
7. registry login
8. image push
9. SBOM and provenance attestations
10. vulnerability scan and policy gate
11. deploy by immutable digest or promote image digest

Do not publish images before tests unless the workflow clearly marks them as temporary and untrusted.

## GitHub Actions Baseline

Use this as a starting point and adapt registry, tags, secrets, and tests:

```yaml
name: Container CI

on:
  pull_request:
  push:
    branches: [main]
    tags: ['v*.*.*']

permissions:
  contents: read
  packages: write
  id-token: write
  security-events: write

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run tests
        run: |
          # Replace with project commands
          echo "run lint, typecheck, and tests here"

  build:
    runs-on: ubuntu-latest
    needs: test
    steps:
      - uses: actions/checkout@v4

      - uses: docker/setup-buildx-action@v3

      - uses: docker/login-action@v3
        if: github.event_name != 'pull_request'
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - id: meta
        uses: docker/metadata-action@v5
        with:
          images: ghcr.io/${{ github.repository }}
          tags: |
            type=ref,event=branch
            type=ref,event=tag
            type=sha,prefix=sha-

      - id: build
        uses: docker/build-push-action@v6
        with:
          context: .
          file: ./Dockerfile
          target: runtime
          push: ${{ github.event_name != 'pull_request' }}
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
          sbom: true
          provenance: true
```

Pin actions to commit SHAs in high-assurance repos. If using version tags, use Dependabot to track action updates.

## Docker Build Practices In CI

Prefer Buildx and BuildKit. Use GitHub Actions cache for CI speed, registry cache for cross-runner or cross-repo reuse when needed, and multi-platform builds only when deployment requires them.

For multi-platform images:

```yaml
platforms: linux/amd64,linux/arm64
```

Build multi-platform images only after confirming dependencies and tests work on each target architecture.

## Tagging And Promotion

Use mutable tags for human convenience, but deploy immutable digests. Good tags include:

- semver tags for releases
- branch tags for non-prod environments
- `sha-<shortsha>` for traceability

Promotion should move a tested digest between environments rather than rebuilding the same commit separately for each environment.

## Scanning Gates

Add one scanner that matches the user's environment. Common choices:

- Docker Scout for Docker-native SBOM/CVE integration and base-image recommendations.
- Trivy for OSS-friendly image, filesystem, dependency, and IaC scanning.
- Snyk/Grype/enterprise scanners when already standardized.

Treat scanner output as an engineering signal. Gate critical or high vulnerabilities according to team policy, but allow documented exceptions for non-exploitable findings with owner and expiry.

## Deployment Safety

Before adding deployment steps, require:

- explicit branch/tag trigger
- target environment name
- secrets source or OIDC cloud auth
- rollback command or previous digest retention
- manual approval for production if the platform supports it

Never put cloud access keys or kubeconfigs directly in workflow YAML. Prefer OIDC federation or environment-scoped secrets.
