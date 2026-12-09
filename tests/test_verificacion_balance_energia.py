"""Verificación por balance de energía: caso 2 (hidrógeno, horizontal) frente a Wang y Mérida (2024).

Referencia: Wang, Z. y Mérida, W. (2024). Thermal performance of cylindrical and spherical
liquid hydrogen tanks. Int. J. Hydrogen Energy 53, 667-683. doi:10.1016/j.ijhydene.2023.11.287
Datos digitalizados de su figura 12 en data/Data_wang_merida.xlsx (hoja 12e_BOG, columnas
t_horiz_h y BOG_horiz_kg_h, en kg/h).

Por qué estos tests (decisión aprobada por Amalia el 2026-12-09, ver ia/AGENTS.md):
el paper declara q'' = 0.5 W/m2 sobre S = 16.08 m2 (Tabla 3), es decir Q_total = 8.04 W,
y su Ec. 23 dice que BOG ~ Q_total / h_LV con un error de ~2 %. Con el calor latente del
hidrógeno de CoolProp (448.7 kJ/kg) eso da 0.0645 kg/h, pero la curva digitalizada se
estabiliza en ~0.084 kg/h, un 30 % más (equivale a h_LV ~ 345 kJ/kg). La referencia no es
consistente con sus propios datos de entrada, de modo que la curva digitalizada no sirve como
criterio de aceptación. Se valida entonces:
  (1) el calor que entra al estanque contra q'' S de la Tabla 3 (geometría y área);
  (2) el BOG del modelo contra la Ec. 23 del paper con h_LV de CoolProp (tolerancia 10 %,
      la misma del criterio original de ia/AGENTS.md);
  (3) se documenta, como test, la inconsistencia de la referencia: si los datos de Wang o el
      h_LV cambiaran, este test avisa.
La diferencia del modelo con la curva digitalizada (~26 %) se reporta en fig02 y en
figs/fig02_verificacion_balance_energia_h2.csv; no se ajustó ningún parámetro.
"""
import numpy as np
import openpyxl
import pytest
import CoolProp.CoolProp as CP

from conftest import RUTA_WANG, CASO2

TOL = 0.10
S_WANG = 16.08              # m^2, área del cilindro, Tabla 3 de Wang y Mérida
Q_WANG = CASO2["q"] * S_WANG  # W


@pytest.fixture(scope="module")
def wang():
    ws = openpyxl.load_workbook(RUTA_WANG, data_only=True)["12e_BOG"]
    filas = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[2] is not None]
    return np.array([r[2] for r in filas]), np.array([r[3] for r in filas])


@pytest.fixture(scope="module")
def bog_balance():
    """BOG [kg/h] de la Ec. 23 de Wang y Mérida con el calor latente de CoolProp."""
    P = CASO2["P"]
    h_lv = CP.PropsSI("H", "P", P, "Q", 1, "Hydrogen") - CP.PropsSI("H", "P", P, "Q", 0, "Hydrogen")
    return Q_WANG / h_lv * 3600


def _bog_kg_h(tk, t_h):
    return np.interp(t_h, tk.data["Time"] / 3600, tk.data["BOG"] * 3600)


def test_wang_merida_calor_de_entrada(tanque_h2_caso2):
    """El calor total que entra en el modelo coincide con q'' S de la Tabla 3 (< 1 %)."""
    q_in = np.asarray(tanque_h2_caso2.data["Q_in"])
    assert q_in[-1] == pytest.approx(Q_WANG, rel=0.01), "Q_in = %.3f W, Wang %.3f W" % (q_in[-1], Q_WANG)


def test_wang_merida_balance_energia(tanque_h2_caso2, bog_balance):
    """BOG del modelo en régimen (t >= 15 h) frente a la Ec. 23 de Wang con h_LV real (<= 10 %)."""
    t = np.linspace(15, 200, 38)
    modelo = _bog_kg_h(tanque_h2_caso2, t)
    dif = np.abs(modelo - bog_balance) / bog_balance
    assert dif.max() <= TOL, "dif máx BOG vs balance = %.1f %% (modelo %.4f, balance %.4f kg/h)" % (
        100 * dif.max(), modelo.mean(), bog_balance)


def test_wang_merida_referencia_inconsistente(tanque_h2_caso2, wang, bog_balance):
    """Documenta el hallazgo: el BOG digitalizado de Wang supera en > 20 % al máximo que permite
    el balance de energía con sus propios datos de entrada, mientras el modelo queda bajo esa cota."""
    t, bog = wang
    m = t >= 15
    exceso_wang = bog[m].mean() / bog_balance - 1
    modelo = _bog_kg_h(tanque_h2_caso2, t[m])
    dif_modelo_curva = np.mean(np.abs(modelo - bog[m]) / bog[m])
    assert exceso_wang > 0.20, "exceso de Wang sobre el balance = %.1f %%" % (100 * exceso_wang)
    assert modelo.max() <= bog_balance * 1.001, "el modelo no puede superar Q/h_LV"
    print("Wang sobre el balance: %.1f %%; modelo vs curva digitalizada: %.1f %%" % (
        100 * exceso_wang, 100 * dif_modelo_curva))
