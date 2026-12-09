# Descripción de los CSV de `figs/`

Cada CSV parte con la fila de encabezado (sin líneas de comentario) para que GitHub lo muestre como tabla. Este archivo lo generan `scripts/barrido.py` y `scripts/caso_base.py`.

| Archivo | Contenido |
|---|---|
| `fig01_geometria_pared_mojada.csv` | LF; fraccion pared mojada horizontal (planas) y vertical (manto+fondo, total con techo); area interfase [m2] |
| `fig02_verificacion_balance_energia_h2.csv` | caso 2 hidrogeno: modelo (cada 600 s) y puntos digitalizados Wang y Merida (hojas 12e, 12d, 12b, 12a) |
| `fig03_bor_vs_lf_nh3.csv` | BOR [%/dia] = BOG/m_L a t=24 h y a t=200 h; NH3; H horizontal (caso nuevo), V vertical techo adiabatico (caso base); dif = 100 (H - V)/V |
| `fig04_bor_vs_tiempo_nh3.csv` | BOR(t) [%/dia] NH3, columnas H_LFx.x horizontal y V_LFx.x vertical |
| `fig05_perfiles_Tv_nh3.csv` | T de cada celda de vapor (z_c, T_j) a varios tiempos, NH3 horizontal; primer punto = interfase (T_sat) |
| `fig06_sensibilidad_nh3.csv` | BOR a 24 h [%/dia], NH3 horizontal; U en W/m2/K, eta_w, T_air en K (U fijo al variar T_air) |
| `fig07_comparacion_n2_nh3.csv` | BOR [%/dia] y BOG [kg/h] a 24 h; H horizontal, V vertical techo adiabatico |
| `fig08_caso_base_cryoevap.csv` | Caso base LN2_small: CryoEvap original (main 859e9ba) vs codigo nuevo en modo vertical; BOG en g/h |
| `tabla_caso_base_nh3.csv` | NH3, estanque vertical del caso base (d = 2.33 m, V = 47.5 m3, U = 0.2 W/m2/K, T_air = 293.15 K, eta_w = 0.97, techo adiabatico), BOG a 24 h, malla de 41 caras |
| `tabla_diferencias_base_vs_nuevo.csv` | NH3 a t = 24 h. H = horizontal (caso nuevo); V = vertical con techo adiabatico (caso base). Q_in = calor total que entra; Q_L al liquido por la pared mojada; Q_V por la pared seca (eta_w va al liquido); Q_VL del vapor al liquido. BOR en %/dia; BOR_por_kW = BOR/Q_in. (1 + dif_BOR) = (1 + dif_Qin) (1 + dif_BOR_por_W): calor extra por area vs. donde entra el calor. |
