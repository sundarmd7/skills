# Container Security And Supply Chain Guidance

## Image Hardening Checklist

For production images, prefer:

- explicit base image versions, optionally digest-pinned
- minimal final stage with only runtime dependencies
- non-root `USER`
- no embedded secrets or local config files
- no build tools in final image unless required at runtime
- exec-form `CMD` or `ENTRYPOINT`
- narrow filesystem permissions
- documented writable directories
- health check when useful
- vulnerability scanning before deployment
- SBOM/provenance attestations where the registry and build tooling support them

## Runtime Restrictions

For Compose or deployment manifests, consider:

```yaml
read_only: true
tmpfs:
  - /tmp
cap_drop:
  - ALL
security_opt:
  - no-new-privileges:true
```

Apply these only after verifying the process can run with them. Some apps need writable cache directories, certificate stores, low-port binding capabilities, or timezone/locales.

Avoid:

- `privileged: true`
- mounting `/var/run/docker.sock` into application containers
- host networking without a concrete reason
- broad host bind mounts
- running databases without durable volumes

## Secret Handling

Do not bake secrets into images. Avoid `ARG TOKEN`, `ENV TOKEN`, copied `.env`, SSH keys, npm tokens, pip credentials, and cloud credentials.

Use BuildKit secrets for build-time private dependency access. Use runtime secret managers, Docker secrets, platform secrets, or orchestrator-native mechanisms for runtime secrets.

If a project needs private package installs:

```bash
docker build --secret id=npmrc,src=$HOME/.npmrc .
```

```dockerfile
RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci
```

## Scanning And SBOMs

Use at least one of these in CI for production images:

```bash
docker scout cves image:tag
trivy image image:tag
```

Generate SBOM and provenance during builds when publishing:

```yaml
with:
  sbom: true
  provenance: true
```

Docker Scout uses SBOM and image metadata to analyze vulnerabilities and provide remediation context. Trivy is a common OSS scanner that can produce SARIF for GitHub code scanning.

## Base Image Updates

Pinned tags and digests improve reproducibility, but they require update automation. Add Dependabot, Renovate, Docker Scout recommendations, or a scheduled base-image rebuild process.

Avoid treating a clean scan as proof of safety. Scanners detect known issues; supply-chain controls, provenance, minimal images, and secret hygiene reduce additional risk.

## Signing And Provenance

For higher assurance:

- publish provenance attestations with Buildx/build-push-action
- sign images with Cosign or registry-native signing
- verify signatures or attestations before deployment when the platform supports it
- deploy by digest rather than tag

Use GitHub OIDC for signing/deployment auth rather than long-lived static credentials when possible.
