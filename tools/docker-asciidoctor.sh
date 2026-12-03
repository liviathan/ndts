#!/usr/bin/env bash
# Run an Asciidoctor command inside the official Docker image, with the repo mounted at /documents.
# Usage: tools/docker-asciidoctor.sh asciidoctor-pdf [args...]
set -euo pipefail
IMAGE="${ASCIIDOCTOR_IMAGE:-asciidoctor/docker-asciidoctor:latest}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec docker run --rm \
  -u "$(id -u):$(id -g)" \
  -v "$ROOT:/documents" \
  -w /documents \
  "$IMAGE" "$@"
