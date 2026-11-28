#!/usr/bin/env python3
"""Valida la estructura JSON de los cuadernos y compila las celdas de código.

No ejecuta los cuadernos: el curso incluye input(), errores didácticos y
ciclos infinitos. Omite las celdas con la etiqueta raises-exception (llevan
un SyntaxError intencional) y las que empiezan con un cell magic (%%).
Antes de compilar, quita las líneas de magics de IPython (%, !) y las que
empiezan con pip o conda.
"""

from __future__ import annotations

import ast
import glob
import os
import sys

import nbformat

COMANDOS_INSTALACION = {"pip", "pip3", "conda"}


def cuadernos() -> list[str]:
    rutas = sorted(glob.glob("[0-9][0-9]_*.ipynb"))
    rutas += sorted(glob.glob(os.path.join(
        "ejercicios", "[0-9][0-9]_*_ejercicios.ipynb"
    )))
    rutas += sorted(glob.glob(os.path.join(
        "soluciones", "[0-9][0-9]_*_soluciones.ipynb"
    )))
    return [p for p in rutas if "Copy" not in os.path.basename(p)]


def fuente_celda(cell) -> str:
    source = cell.source
    if isinstance(source, list):
        return "".join(source)
    return source or ""


def empieza_con_cell_magic(fuente: str) -> bool:
    for linea in fuente.splitlines():
        if linea.strip():
            return linea.lstrip().startswith("%%")
    return False


def es_linea_omitida(linea: str) -> bool:
    texto = linea.lstrip()
    if texto.startswith(("%", "!")):
        return True
    if not texto.strip():
        return False
    primer = texto.split(None, 1)[0]
    return primer in COMANDOS_INSTALACION


def fuente_para_compilar(fuente: str) -> str:
    return "\n".join(linea for linea in fuente.splitlines() if not es_linea_omitida(linea))


def main() -> int:
    rutas = cuadernos()
    if not rutas:
        print("[VALIDACIÓN] No se encontraron notebooks.", file=sys.stderr)
        return 1

    fallas: list[str] = []
    omitidas_raises = 0
    for path in rutas:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        for i, cell in enumerate(nb.cells):
            if cell.cell_type != "code":
                continue
            fuente = fuente_celda(cell)
            etiquetas = (cell.metadata or {}).get("tags") or []
            if "raises-exception" in etiquetas:
                omitidas_raises += 1
                continue
            if empieza_con_cell_magic(fuente):
                continue
            fuente = fuente_para_compilar(fuente)
            if not fuente.strip():
                continue
            try:
                compile(
                    fuente,
                    f"{path}[{i}]",
                    "exec",
                    flags=ast.PyCF_ONLY_AST,
                )
            except SyntaxError as exc:
                fallas.append(f"{path} celda {i}: {exc.msg} (línea {exc.lineno})")
        print(f"[OK] {path}")

    print(f"[VALIDACIÓN] Celdas raises-exception omitidas: {omitidas_raises}")
    if fallas:
        print("\n[VALIDACIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(f"[VALIDACIÓN] Estructura y compilación correctas en {len(rutas)} cuadernos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
