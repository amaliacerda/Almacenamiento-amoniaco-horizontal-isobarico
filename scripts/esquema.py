"""Esquema físico del modelo (sección transversal del estanque horizontal y volumen de control).

Uso:  python3 scripts/esquema.py   ->  figs/fig00_esquema_fisico.pdf y .png

Dibuja los flujos de masa (B_L, G(z), BOG), energía (Q_L, Q_wi, calor de pared al vapor,
Q_VL, conducción F y advección G h) y momentum (presión uniforme, velocidad desde la
continuidad) con la misma nomenclatura que docs/ecuaciones.md y src/horizontal/.
Elaborado con ayuda de IA (declarado en el README).
"""
import os
import sys

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIGS = os.path.join(RAIZ, "figs")

AZUL_L, AZUL_V = "#6aa6e6", "#e8f0fa"
ROJO, ROJO_O, VERDE, VIOLETA, GRIS, NEGRO = "#d9412b", "#8f1d10", "#1b8f5a", "#6250d6", "#52514e", "#222222"


def flecha(ax, x0, y0, x1, y1, color, lw=2.0, ms=12, **kw):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=ms, **kw))


def panel_seccion(ax):
    R, h = 1.0, 0.62           # radio y nivel del líquido (adimensional, solo dibujo)
    th = np.linspace(0, 2 * np.pi, 400)
    # líquido: segmento circular bajo z = h (z medido desde el fondo, y = z - R)
    yl = h - R
    x_l = np.sqrt(R ** 2 - yl ** 2)
    arc = np.linspace(np.pi - np.arcsin(yl / R), 2 * np.pi + np.arcsin(yl / R), 300)
    ax.fill(np.concatenate([np.cos(arc), [-x_l]]), np.concatenate([np.sin(arc), [yl]]), color=AZUL_L, zorder=1)
    # vapor
    arc_v = np.linspace(np.arcsin(yl / R), np.pi - np.arcsin(yl / R), 300)
    ax.fill(np.cos(arc_v), np.sin(arc_v), color=AZUL_V, zorder=1)
    # capas (celdas) del vapor
    zf = yl + (R - yl) * np.linspace(0, 1, 9)
    for k, z in enumerate(zf[1:-1], 1):
        xx = np.sqrt(R ** 2 - z ** 2)
        ax.plot([-xx, xx], [z, z], color=GRIS, lw=0.6, ls=(0, (3, 3)), zorder=2)
    # celda j resaltada
    j0, j1 = zf[4], zf[5]
    xx0, xx1 = np.sqrt(R ** 2 - j0 ** 2), np.sqrt(R ** 2 - j1 ** 2)
    ax.fill([-xx0, xx0, xx1, -xx1], [j0, j0, j1, j1], color="#ffd48a", alpha=0.75, zorder=2)
    ax.text(0.45, 0.5 * (j0 + j1), "celda j", fontsize=7.5, va="center", ha="center", zorder=5)
    # pared
    ax.plot(R * np.cos(th), R * np.sin(th), color=NEGRO, lw=3, zorder=3)
    # interfase
    ax.plot([-x_l, x_l], [yl, yl], color=AZUL_L, lw=0, zorder=3)
    ax.plot([-x_l, x_l], [yl, yl], color="#1d5fa8", lw=1.6, zorder=3)
    # venteo
    ax.plot([0, 0], [R, R + 0.22], color=NEGRO, lw=5, solid_capstyle="butt", zorder=3)
    flecha(ax, 0, R + 0.24, 0, R + 0.55, VERDE, lw=2.6, ms=16)
    ax.text(0.06, R + 0.45, "BOG = G(2R)\na T_techo", color=VERDE, fontsize=8.5, va="center", fontweight="bold")
    # textos de fases
    ax.text(0, -0.62, "Líquido saturado\nT = T_sat(P), bien mezclado", ha="center", va="center", fontsize=8,
            color="white", fontweight="bold", zorder=4)
    ax.text(-0.38, 0.05, "Vapor estratificado\nT(z, t)", ha="center", va="center", fontsize=8, zorder=4)
    # Q_L: pared mojada
    for a in np.deg2rad([-150, -120, -90, -60, -30]):
        x, y = np.cos(a), np.sin(a)
        if y < yl:
            flecha(ax, 1.33 * x, 1.33 * y, 1.04 * x, 1.04 * y, ROJO, lw=1.8)
    ax.text(0.95, -1.2, "Q_L = U_L A_wet(h) (T_air − T_sat)", color=ROJO, fontsize=8, ha="left")
    # pared seca: U_V P(z)(T_air - T)
    for a in np.deg2rad([25, 55, 125, 155]):
        x, y = np.cos(a), np.sin(a)
        flecha(ax, 1.33 * x, 1.33 * y, 1.04 * x, 1.04 * y, ROJO, lw=1.8)
    ax.text(1.12, 0.98, "Pared seca: U_V P(z) (T_air − T)", color=ROJO, fontsize=8, ha="left")
    ax.text(1.12, 0.82, "• (1 − η_w): al vapor (fuente en cada celda)", color=ROJO, fontsize=7.5, ha="left")
    ax.text(1.12, 0.68, "• η_w: por la pared hasta el líquido → Q_wi", color=ROJO_O, fontsize=7.5, ha="left")
    # Q_wi: conducción por la pared hacia la interfase
    for s in (-1, 1):
        a_arc = np.linspace(np.deg2rad(30), np.arcsin(yl / R), 30)
        xs_ = s * 0.93 * np.cos(a_arc)
        ys_ = 0.93 * np.sin(a_arc)
        ax.plot(xs_[:-3], ys_[:-3], color=ROJO_O, lw=1.6, zorder=4)
        flecha(ax, xs_[-4], ys_[-4], xs_[-1], ys_[-1], ROJO_O, lw=1.6, ms=10)
    ax.text(-1.06, yl + 0.18, "Q_wi", color=ROJO_O, fontsize=8.5, ha="right", fontweight="bold")
    # Q_VL y B_L en la interfase
    flecha(ax, 0.25, yl + 0.25, 0.25, yl + 0.02, "#e0a000", lw=2.0)
    ax.text(0.3, yl + 0.16, "Q_VL = k A(h) ∂T/∂z", color="#b07a00", fontsize=8, va="center", zorder=6,
            bbox=dict(facecolor=AZUL_V, edgecolor="none", pad=1.0))
    flecha(ax, -0.15, yl + 0.02, -0.15, yl + 0.28, VERDE, lw=2.0)
    ax.text(-0.2, yl + 0.18, "B_L", color=VERDE, fontsize=8.5, ha="right", fontweight="bold", va="center")
    # G(z) ascendente
    for z in (zf[2], zf[6]):
        flecha(ax, -0.05, z - 0.08, -0.05, z + 0.08, VERDE, lw=1.4, ms=9)
    ax.text(-0.02, zf[6] + 0.03, "G(z)", color=VERDE, fontsize=8, ha="left")
    # cotas z, h, w(z)
    ax.annotate("", xy=(-1.32, R), xytext=(-1.32, -R), arrowprops=dict(arrowstyle="-|>", color=NEGRO, lw=1))
    ax.text(-1.3, R + 0.1, "z", fontsize=9, ha="center", style="italic")
    ax.text(-1.38, -R, "0", fontsize=8, ha="right", va="center")
    ax.plot([-1.36, -1.28], [R, R], color=NEGRO, lw=1)
    ax.text(-1.38, R - 0.12, "2R", fontsize=8, ha="right", va="center")
    ax.plot([-1.36, -1.28], [yl, yl], color=NEGRO, lw=1)
    ax.text(-1.38, yl, "h", fontsize=9, ha="right", va="center", style="italic")
    zz = zf[3]
    ww = np.sqrt(R ** 2 - zz ** 2)
    ax.annotate("", xy=(ww, zz), xytext=(0, zz), arrowprops=dict(arrowstyle="<->", color=VIOLETA, lw=1.2))
    ax.text(0.5 * ww, zz - 0.07, "w(z)", color=VIOLETA, fontsize=8, ha="center", va="top")
    ax.text(0.0, -1.42, "A(z) = 2 L w(z),  w(z) = √(z (2R − z));  P(z) = 2 L R / w(z) + 4 w(z)", fontsize=8,
            ha="center", color=VIOLETA)
    # momentum
    ax.text(-1.62, -1.62, "Momentum: P uniforme (isobárico con venteo); hidrostática del vapor despreciable;\n"
                          "velocidad del vapor v = G / (ρ A) desde la continuidad (∂(ρA)/∂t + ∂G/∂z = 0).",
            fontsize=7.6, ha="left", va="top", color=NEGRO)
    ax.text(1.12, 0.45, "T_air", fontsize=9, color=ROJO, ha="left", fontweight="bold")
    ax.set_xlim(-1.7, 2.7)
    ax.set_ylim(-1.85, 1.65)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(a) Sección transversal (largo L perpendicular al dibujo)", fontsize=9.5)


def panel_celda(ax):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.fill([2.5, 7.5, 7.0, 3.0], [3.5, 3.5, 6.5, 6.5], color="#ffd48a", alpha=0.75)
    ax.plot([2.5, 7.5, 7.0, 3.0, 2.5], [3.5, 3.5, 6.5, 6.5, 3.5], color=NEGRO, lw=1.2)
    ax.text(5, 5.0, "celda j\nV_j = ∫A dz\nρ_j c_p,j V_j dT_j/dt", ha="center", va="center", fontsize=8.5)
    ax.text(7.6, 6.6, "cara j+1/2, área A(z_j+1/2)", fontsize=7.5, ha="left", va="center")
    ax.text(7.7, 3.4, "cara j−1/2, área A(z_j−1/2)", fontsize=7.5, ha="left", va="center")
    # advección
    flecha(ax, 4.0, 1.6, 4.0, 3.4, VERDE, lw=2)
    ax.text(3.9, 2.4, "G_j−1/2 h(T_j−1)", color=VERDE, fontsize=8, ha="right")
    flecha(ax, 4.0, 6.6, 4.0, 8.4, VERDE, lw=2)
    ax.text(3.9, 7.6, "G_j+1/2 h(T_j)\n(upwind)", color=VERDE, fontsize=8, ha="right")
    # conducción
    flecha(ax, 6.0, 8.4, 6.0, 6.6, "#e0a000", lw=2)
    ax.text(6.15, 7.7, "F_j+1/2 = k A ∂T/∂z", color="#b07a00", fontsize=8, ha="left")
    flecha(ax, 6.0, 3.4, 6.0, 1.6, "#e0a000", lw=2)
    ax.text(6.15, 2.3, "F_j−1/2", color="#b07a00", fontsize=8, ha="left")
    # pared
    flecha(ax, 0.4, 5.0, 2.65, 5.0, ROJO, lw=2)
    ax.text(0.2, 5.55, "(1 − η_w) U_V P_j (T_air − T_j)", color=ROJO, fontsize=7.6, ha="left")
    ax.text(0.2, 4.35, "P_j = ∫P dz", color=ROJO, fontsize=7.6, ha="left")
    ax.text(5, 0.4, "Continuidad: G_j+1/2 = G_j−1/2 − d(ρ_j V_j)/dt;   G_1/2 = B_L,  G_N+1/2 = BOG\n"
                    "Bordes: T = T_sat en z = h;  F_N+1/2 = 0 en z = 2R (A = 0)", ha="center", fontsize=7.5)
    ax.set_title("(b) Balance de energía de una celda de vapor (volúmenes finitos)", fontsize=9.5)


def main():
    sys.path.insert(0, os.path.join(RAIZ, "scripts"))
    import matplotlib.pyplot as plt
    import barrido as b
    b.estilo()
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 5.2), gridspec_kw=dict(width_ratios=[1.35, 1]))
    panel_seccion(ax[0])
    panel_celda(ax[1])
    fig.suptitle("Esquema del modelo 1D: estanque cilíndrico horizontal isobárico (nomenclatura de docs/ecuaciones.md)",
                 fontsize=10.5)
    fig.tight_layout()
    os.makedirs(FIGS, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(FIGS, "fig00_esquema_fisico." + ext), dpi=200)
    print("  figura: fig00_esquema_fisico")


if __name__ == "__main__":
    main()
