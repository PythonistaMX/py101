#!/usr/bin/env bash
# Descarga el binario oficial de gitleaks, verifica su suma SHA-256
# y recorre el historial completo del repositorio.
# Uso (en la raíz del repo, con historial completo):
#   bash .github/scripts/ejecutar_gitleaks.sh
set -euo pipefail

GITLEAKS_VERSION="8.30.1"
# Suma publicada en gitleaks_8.30.1_checksums.txt para linux_x64.tar.gz
GITLEAKS_TARBALL_SHA256="551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb"
ARCHIVE="gitleaks_${GITLEAKS_VERSION}_linux_x64.tar.gz"
URL="https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/${ARCHIVE}"

WORKDIR="$(mktemp -d)"
trap 'rm -rf "${WORKDIR}"' EXIT

curl --fail --silent --show-error --location "${URL}" -o "${WORKDIR}/${ARCHIVE}"
echo "${GITLEAKS_TARBALL_SHA256}  ${WORKDIR}/${ARCHIVE}" | sha256sum --check --strict
tar -xzf "${WORKDIR}/${ARCHIVE}" -C "${WORKDIR}" gitleaks
chmod 0755 "${WORKDIR}/gitleaks"

"${WORKDIR}/gitleaks" version
"${WORKDIR}/gitleaks" detect --source . --redact --verbose --no-banner
