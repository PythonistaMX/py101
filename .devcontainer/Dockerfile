# Imagen oficial de devcontainers/images (src/python, versión 3.3.4, variante 3.15-trixie),
# fijada por digest. Dependabot (ecosistema docker) propone las actualizaciones.
FROM mcr.microsoft.com/devcontainers/python:3-3.15-trixie@sha256:6e261c4a01a94ab86485a6b9d08083c3e968ea51440c0c24b6efaa771c33312d

# Parches de seguridad de Debian y GitPython corregido (la imagen trae 3.1.60).
RUN apt-get update \
    && export DEBIAN_FRONTEND=noninteractive \
    && apt-get upgrade -y --no-install-recommends \
    && apt-get clean && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --no-cache-dir --upgrade pip "GitPython==3.2.1"
