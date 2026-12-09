"""Caso base: CryoEvap original (sin modificar) frente al código nuevo en modo vertical.

Uso (desde la raíz del repositorio):
    python3 scripts/caso_base.py        # ~30-60 s; escribe figs/fig08_caso_base_cryoevap.*

Caso 1 de ia/AGENTS.md, el notebook LN2_small de CryoEvap (rama main, commit 859e9ba):
nitrógeno, P = 1e5 Pa, d_i = 0.201 m, d_o = 0.204 m, V = 6.75e-3 m^3, LF = 0.278,
U_L = U_V = 0.026 W/m^2/K, T_air = 298.15 K, eta_w = 0.963, dz = 0.005 m, t = 2 tau.
Ambos modelos usan la misma malla. Es el mismo caso que tests/test_limite_vertical.py.

Además compara CryoEvap original con el código nuevo (modo vertical) usando AMONÍACO en el
estanque vertical del caso base del barrido (d = 2.33 m, V = 47.5 m^3, U = 0.2 W/m^2/K,
T_air = 293.15 K, eta_w = 0.97, techo adiabático), BOG a 24 h para LF = 0.3, 0.5 y 0.8.
Escribe figs/tabla_caso_base_nh3.csv.
"""
import os
import sys

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "src"))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))

PAR = dict(d_i=0.201, d_o=0.204, V=6.75e-3, LF=0.278, U=0.026, T_air=298.15, eta_w=0.963, P=100000.0)


def preparar(tk, nuevo):
    """Configura el estanque como en el notebook LN2_small y devuelve el tiempo final [s]."""
    from cryoevap.cryogens import Cryogen
    c = Cryogen(name="nitrogen")
    c.set_coolprops(PAR["P"])
    tk.cryogen = c
    if nuevo:
        tk.set_HeatTransProps(U_L=PAR["U"], U_V=PAR["U"], T_air=PAR["T_air"], Q_b_fixed=0, Q_roof=0,
                              eta_w=PAR["eta_w"])
    else:  # CryoEvap original: argumentos posicionales U_L, U_V, T_air
        tk.set_HeatTransProps(PAR["U"], PAR["U"], PAR["T_air"], Q_b_fixed=0, Q_roof=0, eta_w=PAR["eta_w"])
    tau_min = np.floor(tk.tau / 60) + 1
    n_z = 1 + int(np.round(tk.l_V / 0.005))
    tk.z_grid = np.linspace(0, 1, n_z)
    tk.U_roof = 0
    tk.time_interval = 60
    return 60 * tau_min * 2


def comparar_nh3(LFs=(0.3, 0.5, 0.8), t_h=24, n_caras=41):
    """CryoEvap original vs. código nuevo (vertical) con NH3 en el estanque vertical del barrido."""
    import csv
    from cryoevap.cryogens import Cryogen
    from cryoevap.storage_tanks import Tank
    from horizontal import HorizontalTank
    import barrido as b
    filas = []
    for LF in LFs:
        out = {}
        for nombre in ("original", "nuevo"):
            if nombre == "nuevo":
                tk = HorizontalTank(b.D, b.D, b.V_TOT, LF=LF, orientacion="vertical")
            else:
                tk = Tank(b.D, b.D, b.V_TOT, LF)
            c = Cryogen(name="ammonia")
            c.set_coolprops(b.P_NH3)
            tk.cryogen = c
            if nombre == "nuevo":
                tk.set_HeatTransProps(U_L=b.U_NH3, U_V=b.U_NH3, T_air=b.T_AIR, Q_b_fixed=None, Q_roof=0,
                                      eta_w=b.ETA_W)
            else:
                tk.set_HeatTransProps(b.U_NH3, b.U_NH3, b.T_AIR, Q_b_fixed=None, Q_roof=0, eta_w=b.ETA_W)
            tk.z_grid = np.linspace(0, 1, n_caras)
            tk.U_roof = 0
            tk.time_interval = 3600
            tk.evaporate(t_h * 3600)
            out[nombre] = float(np.asarray(tk.data["BOG"])[-1] * 3600)
        dif = 100 * (out["nuevo"] - out["original"]) / out["original"]
        filas.append((LF, out["original"], out["nuevo"], dif))
        print("NH3 vertical LF = %.1f: BOG CryoEvap %.5f kg/h, nuevo %.5f kg/h, dif %.3f %%" % (LF, *filas[-1][1:]))
    from descripciones import registrar
    registrar(os.path.join(RAIZ, "figs"), "tabla_caso_base_nh3.csv",
              "NH3, estanque vertical del caso base (d = %.2f m, V = %.1f m3, U = %.1f W/m2/K, T_air = %.2f K, "
              "eta_w = %.2f, techo adiabatico), BOG a %d h, malla de %d caras" % (b.D, b.V_TOT, b.U_NH3, b.T_AIR,
                                                                                     b.ETA_W, t_h, n_caras))
    with open(os.path.join(RAIZ, "figs", "tabla_caso_base_nh3.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["LF", "BOG_CryoEvap_kg_h", "BOG_nuevo_kg_h", "dif_pct"])
        for fi in filas:
            w.writerow(["%.6g" % v for v in fi])
    print("  tabla: tabla_caso_base_nh3.csv")
    return filas


def main():
    import matplotlib.pyplot as plt
    from cryoevap.storage_tanks import Tank
    from horizontal import HorizontalTank
    import barrido as b

    nuevo = HorizontalTank(PAR["d_i"], PAR["d_o"], PAR["V"], LF=PAR["LF"], orientacion="vertical")
    t_f = preparar(nuevo, True)
    print("Código nuevo, modo vertical ...")
    nuevo.evaporate(t_f)
    orig = Tank(PAR["d_i"], PAR["d_o"], PAR["V"], PAR["LF"])
    preparar(orig, False)
    print("CryoEvap original ...")
    orig.evaporate(t_f)

    t_h = np.asarray(nuevo.data["Time"]) / 3600
    bog_n, bog_o = np.asarray(nuevo.data["BOG"]) * 3.6e6, np.asarray(orig.data["BOG"]) * 3.6e6  # g/h
    tv_n, tv_o = np.asarray(nuevo.data["Tv_avg"]), np.asarray(orig.data["Tv_avg"])
    d_bog = 100 * (bog_n - bog_o) / bog_o
    d_tv = 100 * (tv_n - tv_o) / tv_o

    b.estilo()
    fig, ax = plt.subplots(1, 3, figsize=(8.6, 3.2))
    ax[0].plot(t_h[1:], bog_o[1:], color=b.NARANJA, lw=2.6, label="CryoEvap original")
    ax[0].plot(t_h[1:], bog_n[1:], color=b.AZUL, ls="--", label="Código nuevo (vertical)")
    ax[0].set_ylabel("BOG [g/h]"); ax[0].set_title("(a) BOG"); ax[0].legend(loc="lower right")
    ax[1].plot(t_h, tv_o, color=b.NARANJA, lw=2.6, label="CryoEvap original")
    ax[1].plot(t_h, tv_n, color=b.AZUL, ls="--", label="Código nuevo (vertical)")
    ax[1].set_ylabel("T media del vapor [K]"); ax[1].set_title("(b) Temperatura media del vapor")
    ax[1].legend(loc="lower right")
    ax[2].plot(t_h[1:], d_bog[1:], color=b.AZUL, label="BOG")
    ax[2].plot(t_h, d_tv, color=b.VIOLETA, ls=":", label="T media del vapor")
    ax[2].axhline(1, color=b.ROJO, lw=0.8, ls="--"); ax[2].axhline(-1, color=b.ROJO, lw=0.8, ls="--")
    ax[2].set_ylim(-1.5, 1.5)
    ax[2].set_ylabel("Diferencia relativa [%]"); ax[2].set_title("(c) Nuevo − original (criterio ±1 %)")
    ax[2].legend(loc="lower right")
    for a in ax:
        a.set_xlabel("Tiempo [h]")
    fig.suptitle("Caso base: LN₂ en el estanque vertical del notebook LN2_small de CryoEvap", fontsize=9.5)
    fig.tight_layout()
    b.guardar(fig, "fig08_caso_base_cryoevap",
              "Caso base LN2_small: CryoEvap original (main 859e9ba) vs codigo nuevo en modo vertical; BOG en g/h",
              dict(t_h=t_h, BOG_original_g_h=bog_o, BOG_nuevo_g_h=bog_n, Tv_avg_original_K=tv_o,
                   Tv_avg_nuevo_K=tv_n, dif_BOG_pct=d_bog, dif_Tv_avg_pct=d_tv),
              nota="d_i = 0.201 m, V = 6.75 L, LF = 0.278, U = 0.026 W/m²/K, T_air = 298.15 K, η_w = 0.963. "
                   "El primer registro del BOG de CryoEvap (t = 0) se omite: sale de diferencias finitas.")
    print("dif máx |BOG| (t > 0) = %.3f %%, dif máx |Tv_avg| = %.4f %%" % (np.abs(d_bog[1:]).max(), np.abs(d_tv).max()))
    print("error masa = %.2e, error energía = %.2e" % (nuevo.data["error_masa"], nuevo.data["error_energia"]))
    comparar_nh3()


if __name__ == "__main__":
    main()
