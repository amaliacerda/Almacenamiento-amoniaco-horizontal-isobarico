# Modelo 1D de evaporación isobárica en estanques cilíndricos horizontales (P12, IIQ3843 2026)

## Ejecución y reproducibilidad

### Instalación

Requiere git y Python (los resultados y los tests se generaron con Python 3.13.18).
`requirements.txt` (pip) fija las versiones exactas usadas; `environment.yml` (conda) da
versiones mínimas. CryoEvap se instala **sin modificar** desde su repositorio
(rama `main`, commit `859e9ba`), porque no está en PyPI.

```bash
git clone https://github.com/amaliacerda/almacenamiento-amoniaco-horizontal-isobarico.git
cd almacenamiento-amoniaco-horizontal-isobarico
python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install --no-deps -e .
```

Con conda: `conda env create -f environment.yml && conda activate cryosoft-horizontal && pip install --no-deps -e .`

### Cómo ejecutar cada caso y reproducir cada figura

Todos los comandos se corren desde la raíz del repositorio. Las figuras se guardan en `figs/`
como PDF (vectorial), PNG (200 dpi) y CSV con los datos graficados (qué contiene cada CSV: `figs/LEEME_CSV.md`).

| Qué | Comando | Salida | Tiempo aprox. |
|---|---|---|---|
| Caso base: CryoEvap original vs. código nuevo en modo vertical (LN₂, notebook LN2_small, y NH₃ en el estanque vertical del barrido) | `python3 scripts/caso_base.py` | `fig08_caso_base_cryoevap`, `tabla_caso_base_nh3.csv` | 1 min |
| Caso nuevo (horizontal, NH₃) frente al vertical, verificación con Wang y Mérida, sensibilidad y tablas | `python3 scripts/barrido.py` | `fig01` a `fig07`, `tabla_*.csv` | 30–60 s (4 procesos) |
| Rehacer solo las figuras del barrido (sin simular) | `python3 scripts/barrido.py --usar-cache` | igual que arriba | 10 s |
| Esquema físico | `python3 scripts/esquema.py` | `fig00_esquema_fisico` | 5 s |
| Verificación completa (84 tests) | `python3 -m pytest -q` | resultado en la terminal | 35 s |

| Figura / tabla | Contenido |
|---|---|
| `fig00_esquema_fisico` | Esquema del sistema: flujos de masa, energía y momentum; volumen de control de una celda |
| `fig01_geometria_pared_mojada` | Fracción de pared mojada y área de la interfase vs. llenado (horizontal y vertical) |
| `fig02_verificacion_balance_energia_h2` | Verificación por balance de energía con hidrógeno frente a Wang y Mérida (2024): cota Q/h_LV, curva de Wang y lo que coincide |
| `fig03_bor_vs_lf_nh3` | BOR vs. llenado: caso nuevo (horizontal) vs. caso base (vertical, techo adiabático), con diferencias relativas |
| `fig04_bor_vs_tiempo_nh3` | Transitorio del BOR |
| `fig05_perfiles_Tv_nh3` | Perfiles de temperatura del vapor |
| `fig06_sensibilidad_nh3` | Sensibilidad a U, η_w y T_air |
| `fig07_comparacion_n2_nh3` | Nitrógeno vs. amoníaco en el mismo estanque |
| `fig08_caso_base_cryoevap` | Caso base: CryoEvap original vs. código nuevo (diferencias < 1 %) |
| `tabla_diferencias_base_vs_nuevo.csv` | BOR, BOG, calores, BOR por kW y descomposición de la diferencia horizontal vs. vertical a 24 h (calor extra que entra vs. BOR por watt) |
| `tabla_caso_base_nh3.csv` | BOG de CryoEvap original vs. código nuevo (vertical) con NH₃, a 24 h |
| `tabla_conservacion.csv` | Error relativo de masa y energía de cada corrida |
| `tabla_malla.csv` | Convergencia de malla (20, 40, 80 y 160 celdas) |

### Parámetros de los casos

- **Caso base (vertical, CryoEvap):** LN₂, P = 100 kPa, d_i = 0.201 m, d_o = 0.204 m, V = 6.75 L, LF = 0.278,
  U = 0.026 W/m²/K, T_air = 298.15 K, η_w = 0.963. En el barrido, el caso base es el estanque vertical
  con el mismo volumen, diámetro y U que el horizontal, con techo adiabático (convención de CryoEvap).
- **Caso nuevo (horizontal, NH₃):** versión refrigerada hipotética de un camión cisterna de amoníaco
  (CIMC NTV9400GYQL: Φ 2330 mm, 47.5 m³ efectivos; el camión real lleva NH₃ presurizado a temperatura
  ambiente). P = 101325 Pa, d = 2.33 m, tapas planas, L = 11.14 m (para V = 47.5 m³), U = 0.2 W/m²/K,
  T_air = 293.15 K, η_w = 0.97, LF = 0.1 a 0.9, 200 h. Los parámetros están al inicio de `scripts/barrido.py`.
- **Verificación con Wang y Mérida (horizontal, H₂):** tanque cilíndrico de Wang y Mérida (2024), Tabla 3: V = 4.89 m³,
  D = 1.676 m, L = 2.217 m, q'' = 0.5 W/m², LF = 0.30, 101.3 kPa, 200 h.

### Verificación

- Conservación de masa y energía (criterio < 1 %): `tests/test_conservacion.py` y `figs/tabla_conservacion.csv`.
  Error máximo en el barrido: 1.5e-6 (masa) y 3.5e-7 (energía).
- Caso base: el código nuevo en modo vertical reproduce CryoEvap original con diferencias < 0.15 % en BOG y
  < 0.05 % en la temperatura media del vapor con LN₂ (`tests/test_limite_vertical.py`, `fig08`), y < 0.2 % en
  BOG con NH₃ en el estanque vertical del barrido (`tabla_caso_base_nh3.csv`).
- Convergencia de malla: `tests/test_convergencia_malla.py` y `figs/tabla_malla.csv`.
- Verificación por balance de energía con Wang y Mérida: `tests/test_verificacion_balance_energia.py` (ver su docstring y `fig02`).
- Otras verificaciones independientes (calores con fórmulas cerradas, límites η_w = 0 y 1, geometría):
  `tests/test_verificacion_independiente.py`, `tests/test_geometria.py`, `tests/test_sin_calor_al_vapor.py`.

### Estructura del repositorio y código modificado

```
src/horizontal/     CÓDIGO NUEVO (la modificación): modelo horizontal
  geometria.py        A(z), P(z), V_L(h), A_wet(h) e integrales exactas por celda
  tanque_horizontal.py  clase HorizontalTank (hereda de cryoevap Tank): ecuación del vapor en volúmenes finitos
  propiedades.py      tablas de propiedades del vapor (CoolProp) con splines
  balances.py         errores de conservación de masa y energía
scripts/            barrido.py, caso_base.py, esquema.py (generan figs/)
tests/              pruebas (pytest)
docs/ecuaciones.md  ecuaciones que resuelve el código, con la misma nomenclatura que el esquema
data/               Data_wang_merida.xlsx (datos digitalizados, rama HorizontalTank de CryoEvap)
figs/               figuras y tablas generadas
ia/                 material generado con IA (agentes de Claude Code, reporte de un agente, registro de decisiones)
```

CryoEvap no se modifica: se instala como dependencia y `HorizontalTank` hereda de `cryoevap.storage_tanks.Tank`
y reutiliza `cryoevap.cryogens.Cryogen`. Todo el código propio está en `src/horizontal/`, `scripts/` y `tests/`.

Código base: CryoEvap, F. Huerta y colaboradores, https://github.com/felipehuerta17/CryoEvap
(rama `main`, commit `859e9ba`), licencia GPL-3.0. Este repositorio adapta ese código y se distribuye
bajo la misma licencia (`LICENSE`).
