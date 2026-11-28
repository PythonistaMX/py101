#!/usr/bin/env python3
"""Plantilla reutilizable para generar figuras SIN texto: diagramas de Venn y
diagramas de flujo. Los rótulos se explican en la celda Markdown contigua.

Convenciones visuales (se repiten en cada cuaderno que usa las figuras):
  * Flechas verdes continuas: la condición es verdadera.
  * Flechas rojas discontinuas: la condición es falsa.
  * Elipse: inicio o fin. Rombo: decisión. Rectángulo: bloque de código.
  * Rectángulo o elipse naranja: la instrucción que se explica (continue, break, exit()).
  * Venn: el círculo de línea continua es el conjunto A y el de línea discontinua es B;
    la región azul oscuro es el resultado de la operación.

Uso:  python generar_figuras.py <carpeta_de_salida>
Requiere: matplotlib.
"""
import sys, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle

AZUL_CLARO, NARANJA_CLARO, AZUL_OSCURO = '#a9c4e8', '#f7d7b5', '#16327a'
VERDE, ROJO, RESALTE = '#1b7f3b', '#b3261e', '#f4a259'
LW = 1.8

# ---------------------------------------------------------------- Venn
def _venn(nombre, carpeta, dibujo):
    fig, ax = plt.subplots(figsize=(4.2, 3.2), dpi=100)
    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-1.95, 1.95); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((-2.55, -1.9), 5.1, 3.8, fill=False, ec='#555555', lw=1.2))  # universo
    dibujo(ax)
    fig.savefig(os.path.join(carpeta, nombre), bbox_inches='tight', pad_inches=0.05, facecolor='white')
    plt.close(fig)

def _c(x, r, fc, ls='-', z=1):
    return Circle((x, 0), r, fc=fc, ec='black', lw=LW, ls=ls, zorder=z)

def _clip(ax, parche_recorte, parche):
    ax.add_patch(parche); parche.set_clip_path(parche_recorte)

def venn_dos(ax, resultado):
    A = _c(-0.7, 1.2, AZUL_CLARO); B = _c(0.7, 1.2, NARANJA_CLARO, '--')
    if resultado == 'ninguno':
        ax.add_patch(A); ax.add_patch(B)
    elif resultado == 'interseccion_suave':
        ax.add_patch(A); ax.add_patch(B)
        r = _c(-0.7, 1.2, 'none'); ax.add_patch(r)
        _clip(ax, r, Circle((0.7, 0), 1.2, fc='#7f95c4', ec='none', zorder=2))
        ax.add_patch(_c(-0.7, 1.2, 'none', z=3)); ax.add_patch(_c(0.7, 1.2, 'none', '--', 3))
    elif resultado == 'union':
        ax.add_patch(_c(-0.7, 1.2, AZUL_OSCURO)); ax.add_patch(_c(0.7, 1.2, AZUL_OSCURO, '--'))
    elif resultado == 'interseccion':
        ax.add_patch(A); ax.add_patch(B)
        r = _c(-0.7, 1.2, 'none'); ax.add_patch(r)
        _clip(ax, r, Circle((0.7, 0), 1.2, fc=AZUL_OSCURO, ec='none', zorder=2))
        ax.add_patch(_c(-0.7, 1.2, 'none', z=3)); ax.add_patch(_c(0.7, 1.2, 'none', '--', 3))
    elif resultado == 'diferencia':   # A - B
        ax.add_patch(_c(-0.7, 1.2, AZUL_OSCURO)); ax.add_patch(_c(0.7, 1.2, NARANJA_CLARO, '--', 2))
        ax.add_patch(_c(-0.7, 1.2, 'none', z=3))
    elif resultado == 'simetrica':
        ax.add_patch(_c(-0.7, 1.2, AZUL_OSCURO)); ax.add_patch(_c(0.7, 1.2, AZUL_OSCURO, '--'))
        r = _c(-0.7, 1.2, 'none'); ax.add_patch(r)
        _clip(ax, r, Circle((0.7, 0), 1.2, fc='#dfe8f6', ec='none', zorder=2))
        ax.add_patch(_c(-0.7, 1.2, 'none', z=3)); ax.add_patch(_c(0.7, 1.2, 'none', '--', 3))

def venn_subconjunto(ax):     # A dentro de B: A es subconjunto de B
    ax.add_patch(Circle((0, 0), 1.5, fc=NARANJA_CLARO, ec='black', lw=LW, ls='--'))
    ax.add_patch(Circle((0.5, -0.55), 0.55, fc=AZUL_OSCURO, ec='black', lw=LW, zorder=2))

def venn_superconjunto(ax):   # B dentro de A: A es superconjunto de B
    ax.add_patch(Circle((0, 0), 1.5, fc=AZUL_CLARO, ec='black', lw=LW))
    ax.add_patch(Circle((0.5, -0.55), 0.55, fc=AZUL_OSCURO, ec='black', lw=LW, ls='--', zorder=2))

def generar_venn(carpeta):
    for n, r in [('conjuntos', 'interseccion_suave'), ('union', 'union'), ('intersection', 'interseccion'),
                 ('difference', 'diferencia'), ('symmetric_difference', 'simetrica'), ('isdisjoint', 'ninguno')]:
        _venn(n + '.png', carpeta, lambda ax, r=r: venn_dos(ax, r))
    _venn('issubset.png', carpeta, venn_subconjunto)
    _venn('issuperset.png', carpeta, venn_superconjunto)

# ------------------------------------------------------- diagramas de flujo
class Flujo:
    def __init__(self, ancho, alto, x0, y0):
        self.fig, self.ax = plt.subplots(figsize=(ancho * 0.8, alto * 0.8), dpi=110)
        self.ax.set_aspect('equal'); self.ax.axis('off')
    def terminal(self, x, y, resalte=False, w=1.3, h=0.7):
        self.ax.add_patch(Ellipse((x, y), w, h, fc=RESALTE if resalte else 'white', ec='black', lw=LW, zorder=2))
    def bloque(self, x, y, resalte=False, w=1.0, h=0.6):
        self.ax.add_patch(Rectangle((x - w/2, y - h/2), w, h, fc=RESALTE if resalte else 'white', ec='black', lw=LW, zorder=2))
    def decision(self, x, y, w=1.6, h=1.0):
        self.ax.add_patch(Polygon([(x - w/2, y), (x, y + h/2), (x + w/2, y), (x, y - h/2)], closed=True, fc='white', ec='black', lw=LW, zorder=2))
    def flecha(self, puntos, tipo='n', cabeza=True):
        col, ls = {'n': ('black', '-'), 'v': (VERDE, '-'), 'f': (ROJO, (0, (5, 3)))}[tipo]
        xs, ys = zip(*puntos)
        if len(puntos) > 2:
            self.ax.plot(xs[:-1], ys[:-1], color=col, lw=LW, ls=ls, solid_capstyle='butt', zorder=1)
        if cabeza:
            self.ax.annotate('', xy=puntos[-1], xytext=puntos[-2], arrowprops=dict(arrowstyle='-|>', color=col, lw=LW, ls=ls, shrinkA=0, shrinkB=0, mutation_scale=16), zorder=3)
        else:
            self.ax.plot(xs, ys, color=col, lw=LW, ls=ls, zorder=1)
    def guardar(self, carpeta, nombre):
        self.ax.relim(); self.ax.autoscale_view(); self.ax.margins(0.06)
        self.fig.savefig(os.path.join(carpeta, nombre), bbox_inches='tight', pad_inches=0.1, facecolor='white')
        plt.close(self.fig)

def if_simple(carpeta):
    f = Flujo(3.6, 5.2, -1.0, -5.0)
    f.terminal(0, 0); f.decision(0, -1.4); f.bloque(2.4, -1.4); f.bloque(0, -3.6); f.terminal(0, -4.8)
    f.flecha([(0, -0.35), (0, -0.9)])
    f.flecha([(0.8, -1.4), (1.9, -1.4)], 'v')
    f.flecha([(2.4, -1.7), (2.4, -2.7), (0.0, -2.7)], 'v')
    f.flecha([(0, -1.9), (0, -2.7)], 'f', cabeza=False)
    f.flecha([(0, -2.7), (0, -3.3)])
    f.flecha([(0, -3.9), (0, -4.45)])
    f.guardar(carpeta, 'if-simple.png')

def if_else(carpeta):
    f = Flujo(3.6, 6.4, -1.0, -6.2)
    f.terminal(0, 0); f.decision(0, -1.4); f.bloque(2.4, -1.4); f.bloque(0, -3.0); f.bloque(0, -5.0); f.terminal(0, -6.0)
    f.flecha([(0, -0.35), (0, -0.9)])
    f.flecha([(0.8, -1.4), (1.9, -1.4)], 'v')
    f.flecha([(0, -1.9), (0, -2.7)], 'f')
    f.flecha([(2.4, -1.7), (2.4, -4.0), (0.0, -4.0)], 'v')
    f.flecha([(0, -3.3), (0, -4.0)], 'n', cabeza=False)
    f.flecha([(0, -4.0), (0, -4.7)])
    f.flecha([(0, -5.3), (0, -5.65)])
    f.guardar(carpeta, 'if-else.png')

def if_elif(carpeta):
    f = Flujo(5.4, 10.8, -1.0, -10.4)
    f.terminal(0, 0)
    ys = [-1.4, -3.2, -5.0]
    for y in ys:
        f.decision(0, y); f.bloque(2.4, y)
    f.bloque(0, -6.8); f.bloque(0, -9.0); f.terminal(0, -10.0)
    f.flecha([(0, -0.35), (0, -0.9)])
    for k, y in enumerate(ys):
        f.flecha([(0.8, y), (1.9, y)], 'v')
        f.flecha([(2.9, y), (3.9, y)], 'v', cabeza=False)
        f.flecha([(0, y - 0.5), (0, (ys[k + 1] + 0.5) if k < 2 else -6.5)], 'f')
    f.flecha([(3.9, -1.4), (3.9, -8.0), (0, -8.0)], 'v')
    f.flecha([(0, -7.1), (0, -8.0)], 'n', cabeza=False)
    f.flecha([(0, -8.0), (0, -8.7)])
    f.flecha([(0, -9.3), (0, -9.65)])
    f.guardar(carpeta, 'if-elif.png')

def _while_base(f, col_x, lazo_x, extra):
    f.terminal(0, 0); f.decision(0, -1.4); f.bloque(col_x, -1.4); f.decision(col_x, -3.0); f.bloque(col_x, -4.6)
    f.flecha([(0, -0.35), (0, -0.9)])
    f.flecha([(0.8, -1.4), (col_x - 0.5, -1.4)], 'v')
    f.flecha([(col_x, -1.7), (col_x, -2.5)])
    f.flecha([(col_x, -3.5), (col_x, -4.3)], 'f')
    f.flecha([(col_x + 0.5, -4.6), (lazo_x, -4.6)], 'n', cabeza=False)
    f.flecha([(lazo_x, -4.6), (lazo_x, -0.75), (0, -0.75)])
    extra()
    f.bloque(0, -6.3); f.terminal(0, -7.4)
    f.flecha([(0, -1.9), (0, -6.0)], 'f')
    f.flecha([(0, -6.6), (0, -7.05)])

def while_simple(carpeta):
    f = Flujo(4.2, 7.6, -1.0, -7.2)
    f.terminal(0, 0); f.decision(0, -1.4); f.bloque(2.4, -1.4); f.bloque(0, -3.4); f.terminal(0, -4.6)
    f.flecha([(0, -0.35), (0, -0.9)])
    f.flecha([(0.8, -1.4), (1.9, -1.4)], 'v')
    f.flecha([(2.4, -1.1), (2.4, -0.75), (0, -0.75)], 'n')
    f.flecha([(0, -1.9), (0, -3.1)], 'f')
    f.flecha([(0, -3.7), (0, -4.25)])
    f.guardar(carpeta, 'while.png')

def while_continue(carpeta):
    f = Flujo(8.6, 8.2, -1.0, -7.8)
    def extra():
        f.bloque(5.8, -3.0, resalte=True)
        f.flecha([(4.8, -3.0), (5.3, -3.0)], 'v')
        f.flecha([(6.3, -3.0), (6.9, -3.0)], 'n', cabeza=False)
    _while_base(f, 4.0, 6.9, extra)
    f.guardar(carpeta, 'while-continue.png')

def while_break(carpeta):
    f = Flujo(7.4, 8.2, -1.0, -7.8)
    def extra():
        f.bloque(2.0, -3.0, resalte=True)
        f.flecha([(3.2, -3.0), (2.5, -3.0)], 'v')
        f.flecha([(1.5, -3.0), (0.0, -3.0)], 'n')
    _while_base(f, 4.0, 5.6, extra)
    f.guardar(carpeta, 'while-break.png')

def while_exit(carpeta):
    f = Flujo(7.4, 8.2, -1.0, -7.8)
    def extra():
        f.terminal(2.0, -3.0, resalte=True, w=1.2, h=0.6)
        f.flecha([(3.2, -3.0), (2.6, -3.0)], 'v')
    _while_base(f, 4.0, 5.6, extra)
    f.guardar(carpeta, 'while-exit.png')

def excepciones(carpeta):
    f = Flujo(9.4, 15.6, -1.0, -15.2)
    f.terminal(0, 0); f.bloque(0, -1.2, w=1.6); f.decision(0, -2.5, w=1.8)
    ys = [-3.4, -5.6, -7.8]
    for y in ys:
        f.decision(3.4, y, w=2.4, h=1.2); f.bloque(6.4, y)
    f.bloque(0, -6.2); f.bloque(0, -10.2); f.decision(0, -11.6, w=2.0, h=1.2); f.terminal(3.6, -11.6, resalte=True, w=1.5, h=0.8)
    f.bloque(0, -13.2); f.terminal(0, -14.3)
    f.flecha([(0, -0.35), (0, -0.9)]); f.flecha([(0, -1.5), (0, -2.0)])
    f.flecha([(0.9, -2.5), (3.4, -2.5), (3.4, -2.8)], 'v')
    f.flecha([(0, -3.0), (0, -5.9)], 'f')
    for k, y in enumerate(ys):
        f.flecha([(4.6, y), (5.9, y)], 'v')
        f.flecha([(6.9, y), (8.2, y)], 'v', cabeza=False)
        if k < 2: f.flecha([(3.4, y - 0.6), (3.4, ys[k + 1] + 0.6)], 'f')
    f.flecha([(3.4, -8.4), (3.4, -9.4)], 'f', cabeza=False)
    f.flecha([(8.2, -3.4), (8.2, -9.4), (0, -9.4)], 'v')
    f.flecha([(3.4, -9.4), (3.0, -9.4)], 'f', cabeza=False)
    f.flecha([(0, -6.5), (0, -9.4)], 'n', cabeza=False)
    f.flecha([(0, -9.4), (0, -9.9)])
    f.flecha([(0, -10.5), (0, -11.0)])
    f.flecha([(1.0, -11.6), (2.85, -11.6)], 'f')
    f.flecha([(0, -12.2), (0, -12.9)], 'v')
    f.flecha([(0, -13.5), (0, -13.95)])
    f.guardar(carpeta, 'excepciones.png')

def generar_flujos(carpeta):
    for fn in (if_simple, if_else, if_elif, while_simple, while_continue, while_break, while_exit, excepciones):
        fn(carpeta)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    generar_venn(out); generar_flujos(out)
    print('Figuras generadas en', out)
