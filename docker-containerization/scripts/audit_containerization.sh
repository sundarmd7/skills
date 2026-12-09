#!/usr/bin/env bash
set -u

ROOT="${1:-.}"
ISSUES=0
WARNINGS=0
INFOS=0

say() { printf '%s\n' "$*"; }
issue() { ISSUES=$((ISSUES + 1)); say "[ISSUE] $*"; }
warn() { WARNINGS=$((WARNINGS + 1)); say "[WARN]  $*"; }
info() { INFOS=$((INFOS + 1)); say "[INFO]  $*"; }

if [ ! -d "$ROOT" ]; then
  say "Usage: $0 [project-root]"
  say "Project root does not exist: $ROOT"
  exit 2
fi

say "Docker containerization audit for: $ROOT"
say ""

find_files() {
  find "$ROOT" -type f "$@" \
    ! -path '*/.git/*' \
    ! -path '*/node_modules/*' \
    ! -path '*/vendor/*' \
    ! -path '*/.venv/*' \
    2>/dev/null
}

DOCKERFILES=$(find_files \( -name 'Dockerfile' -o -name 'Dockerfile.*' \) | sort)
COMPOSEFILES=$(find_files \( -name 'compose.yaml' -o -name 'compose.yml' -o -name 'docker-compose.yaml' -o -name 'docker-compose.yml' -o -name 'compose.*.yaml' -o -name 'compose.*.yml' \) | sort)
WORKFLOWS=$(find_files -path '*/.github/workflows/*' \( -name '*.yml' -o -name '*.yaml' \) | sort)

if [ -z "$DOCKERFILES" ]; then
  warn "No Dockerfile found."
else
  say "Dockerfiles:"
  printf '%s\n' "$DOCKERFILES" | sed 's/^/  - /'
  say ""
fi

if [ ! -f "$ROOT/.dockerignore" ]; then
  warn "No .dockerignore at project root."
else
  for pattern in '.git' '.env' 'node_modules'; do
    if ! grep -Eq "^${pattern//./\.}(/|$)?" "$ROOT/.dockerignore"; then
      info ".dockerignore does not explicitly ignore $pattern."
    fi
  done
fi

while IFS= read -r file; do
  [ -z "$file" ] && continue
  say "Checking $file"

  if ! head -n 1 "$file" | grep -q '^# syntax=docker/dockerfile:'; then
    info "$file: missing Dockerfile syntax directive."
  fi

  if grep -En '^FROM[[:space:]].*:latest([[:space:]]|$)' "$file" >/dev/null; then
    issue "$file: uses a latest base image tag."
  fi

  if awk 'toupper($1)=="FROM" {print $2}' "$file" | grep -Ev '^(scratch|.*[@:].*)$' >/dev/null; then
    warn "$file: at least one FROM image appears unpinned by tag or digest."
  fi

  if ! grep -Eq '^USER[[:space:]]+[^[:space:]]+' "$file"; then
    warn "$file: no USER instruction found; final image may run as root."
  fi

  if grep -En '(^|[[:space:]])(AWS_SECRET|AWS_ACCESS_KEY|PRIVATE_KEY|BEGIN RSA|TOKEN=|PASSWORD=|NPM_TOKEN|GITHUB_TOKEN)' "$file" >/dev/null; then
    issue "$file: possible secret material or secret-like ENV/ARG found."
  fi

  if grep -En '^RUN .*apt-get install' "$file" | grep -vq -- '--no-install-recommends'; then
    warn "$file: apt-get install without --no-install-recommends."
  fi

  if grep -En '^RUN .*apt-get update' "$file" >/dev/null && ! grep -Eq 'rm -rf /var/lib/apt/lists' "$file"; then
    warn "$file: apt-get update without apt list cleanup in the Dockerfile."
  fi

  if grep -En 'chmod[[:space:]]+-R[[:space:]]+777|chmod[[:space:]]+777' "$file" >/dev/null; then
    issue "$file: broad chmod 777 found."
  fi

  if ! grep -Eq '^HEALTHCHECK[[:space:]]+' "$file"; then
    info "$file: no HEALTHCHECK. Add one if the service has a stable probe."
  fi

  if grep -En '^CMD[[:space:]]+[^[]|^ENTRYPOINT[[:space:]]+[^[]' "$file" >/dev/null; then
    warn "$file: shell-form CMD/ENTRYPOINT may handle signals poorly. Prefer exec form when possible."
  fi

done <<EOF2
$DOCKERFILES
EOF2

if [ -n "$COMPOSEFILES" ]; then
  say ""
  say "Compose files:"
  printf '%s\n' "$COMPOSEFILES" | sed 's/^/  - /'

  while IFS= read -r file; do
    [ -z "$file" ] && continue
    if grep -En 'privileged:[[:space:]]*true' "$file" >/dev/null; then
      issue "$file: privileged container enabled."
    fi
    if grep -En "network_mode:[[:space:]]*[\"']?host" "$file" >/dev/null; then
      warn "$file: host networking enabled."
    fi
    if grep -En 'image:[[:space:]].*:latest([[:space:]]|$)' "$file" >/dev/null; then
      issue "$file: uses latest image tag."
    fi
    if grep -En 'PASSWORD:|TOKEN:|SECRET:|KEY:' "$file" >/dev/null; then
      warn "$file: possible inline secret value or secret-shaped environment key. Verify values are not committed."
    fi
    if ! grep -Eq 'healthcheck:' "$file"; then
      info "$file: no healthcheck entries found."
    fi
  done <<EOF3
$COMPOSEFILES
EOF3
fi

if [ -n "$WORKFLOWS" ]; then
  say ""
  say "GitHub Actions workflows:"
  printf '%s\n' "$WORKFLOWS" | sed 's/^/  - /'

  workflow_has() {
    local pattern="$1"
    while IFS= read -r workflow; do
      [ -z "$workflow" ] && continue
      if grep -Eq "$pattern" "$workflow"; then
        return 0
      fi
    done <<EOF4
$WORKFLOWS
EOF4
    return 1
  }

  if workflow_has "docker/build-push-action"; then
    if ! workflow_has "cache-from:.*type=gha|cache-to:.*type=gha"; then
      info "Docker build workflow does not appear to use GitHub Actions build cache."
    fi
    if ! workflow_has "sbom:[[:space:]]*true"; then
      warn "Docker build workflow does not appear to enable SBOM attestation."
    fi
    if ! workflow_has "provenance:[[:space:]]*true"; then
      warn "Docker build workflow does not appear to enable provenance attestation."
    fi
    if ! workflow_has "docker/scout-action|aquasecurity/trivy-action|trivy image|docker scout"; then
      warn "Docker build workflow does not appear to scan the image."
    fi
  fi
fi

say ""
say "Summary: $ISSUES issue(s), $WARNINGS warning(s), $INFOS info item(s)."

if [ "$ISSUES" -gt 0 ]; then
  exit 1
fi
exit 0
