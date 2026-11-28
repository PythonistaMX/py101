#!/usr/bin/env python3
"""Comprueba que el dominio del sitio de la marca solo aparezca
como enlace del logo de portada.

El único uso permitido es, en la primera celda Markdown de un cuaderno
(la del logo), el enlace canónico del logo. Cualquier otra mención, en
cualquier celda, archivo o forma, hace fallar la revisión.
"""

from __future__ import annotations

import json
import os
import re
import sys
from collections.abc import Iterable

DOMINIO = "pythonista" + ".io"
PERMISO = re.compile(
    r"\[!\[" + re.escape(DOMINIO) + r"\]\((?:\.\./)*img/pythonista\.png\)\]"
    r"\(https://www\." + re.escape(DOMINIO) + r"\)"
)
MENCION = re.compile(re.escape(DOMINIO), re.IGNORECASE)
OMITIR_DIRS = {".git", ".venv", "venv", "__pycache__", ".ipynb_checkpoints"}


def fuente(cell: dict) -> str:
    src = cell.get("source", "")
    if isinstance(src, list):
        return "".join(src)
    return src or ""


def iterar_archivos(raiz: str) -> Iterable[str]:
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d not in OMITIR_DIRS]
        for name in filenames:
            yield os.path.join(dirpath, name)


def revisar_cuaderno(path: str) -> list[str]:
    with open(path, encoding="utf-8") as fh:
        nb = json.load(fh)
    fallas: list[str] = []
    cells = nb.get("cells") or []
    primera_md = next(
        (i for i, c in enumerate(cells) if c.get("cell_type") == "markdown"),
        None,
    )
    for i, cell in enumerate(cells):
        partes: list[tuple[str, str]] = [("fuente", fuente(cell))]
        partes.append(
            (
                "metadatos",
                json.dumps(cell.get("metadata") or {}, ensure_ascii=False),
            )
        )
        for j, out in enumerate(cell.get("outputs") or []):
            partes.append((f"salida {j}", json.dumps(out, ensure_ascii=False)))
        for origen, texto in partes:
            if (
                i == primera_md
                and cell.get("cell_type") == "markdown"
                and origen == "fuente"
            ):
                texto = PERMISO.sub("", texto)
            if MENCION.search(texto):
                donde = (
                    f"celda {i}"
                    if origen == "fuente"
                    else f"celda {i} ({origen})"
                )
                fallas.append(f"{path}: {donde}")
    meta = json.dumps(nb.get("metadata") or {}, ensure_ascii=False)
    if MENCION.search(meta):
        fallas.append(f"{path}: metadatos del cuaderno")
    return fallas


def revisar_texto(path: str) -> list[str]:
    try:
        with open(path, encoding="utf-8") as fh:
            lineas = fh.readlines()
    except (UnicodeDecodeError, OSError):
        try:
            with open(path, "rb") as fh:
                bruto = fh.read()
        except OSError:
            return []
        if b"\x00" in bruto:
            return []
        lineas = bruto.decode("utf-8", "replace").splitlines(keepends=True)
    fallas: list[str] = []
    for num, linea in enumerate(lineas, start=1):
        if MENCION.search(linea):
            fallas.append(f"{path}:{num}")
    return fallas


def main() -> int:
    raiz = "."
    fallas: list[str] = []
    for path in sorted(iterar_archivos(raiz)):
        rel = os.path.relpath(path, raiz)
        if rel.endswith(".ipynb"):
            fallas.extend(revisar_cuaderno(rel))
        else:
            fallas.extend(revisar_texto(rel))
    if fallas:
        print(
            f"[MARCA] Menciones de {DOMINIO} no permitidas:",
            file=sys.stderr,
        )
        for item in fallas:
            print(f"  - {item}", file=sys.stderr)
        return 1
    print("[MARCA] Solo aparece el enlace del logo de portada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
