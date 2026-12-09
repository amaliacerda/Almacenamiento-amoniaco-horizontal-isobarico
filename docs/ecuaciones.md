# Ecuaciones del modelo: estanque cilíndrico horizontal isobárico

> **Texto generado con IA** (Claude Opus 5.5, en Claude Code), como documentación técnica del
> código; declarado en `ia/README.md`. No es parte del texto del informe (README.md y modelo.md).

Referencia de las ecuaciones que resuelve el código (`src/horizontal/`). Unidades SI.
Actualizado el 2026-12-09 para coincidir con la implementación (forma conservativa
con flujo de masa G(z), propiedades locales por celda); aprobado por Amalia.

## Notación
- R: radio interior; D = 2R; L: largo de la parte cilíndrica; d_o: diámetro exterior.
- z: altura desde el fondo (z = 0 fondo, z = 2R techo). h: nivel del líquido.
- w(z) = sqrt(z (2R - z)): media cuerda. theta(h) = acos((R - h)/R).
- Tapas planas salvo que ia/AGENTS.md diga otra cosa.

## 1. Geometría
- Área de una rebanada horizontal: A(z) = 2 L w(z). Área de interfase: A(h).
- Volumen de líquido: V_L(h) = L [R^2 theta - (R - h) sqrt(2Rh - h^2)].
  h se obtiene de V_L numéricamente (brentq).
- Pared por unidad de altura: P(z) = 2 L R_o / w(z) + 4 w(z)
  (manto con el radio exterior R_o = d_o/2, como pi d_o en CryoEvap, + dos tapas planas
  con el radio interior). Con d_o = d_i (casos 2 y 3) R_o = R.
  P es singular en z = 0 y z = 2R, pero su integral es finita.
- Área mojada: A_wet(h) = 2 L R theta + 2 [R^2 theta - (R - h) sqrt(2Rh - h^2)].
- Área seca: A_dry = 2 pi R L + 2 pi R^2 - A_wet(h).
- Integrales por celda [z0, z1] (usar estas, no evaluar A o P en un punto):
  - volumen: integral de A(z) dz
  - pared: integral de P(z) dz = 2 L R [phi(z1) - phi(z0)] + 2 [S(z1) - S(z0)],
    con phi(z) = acos((R - z)/R) y S(z) = R^2 phi(z) - (R - z) w(z).
- Con tapas hemisféricas: sumar a A(z) el término pi w(z)^2, al volumen el de
  la esfera cortada, y a la pared el área de la esfera cortada (2 pi R por unidad de altura).

## 2. Líquido (saturado a T_sat(P), bien mezclado)
  dV_L/dt = -(Q_L + Q_VL + Q_wi) / (rho_L dH_LV)
  B_L     = (Q_L + Q_VL + Q_wi) / dH_LV
  Q_L     = U_L A_wet(h) (T_air - T_sat)
  Q_VL    = k A(h) dT/dz |_(z = h)
  Q_wi    = eta_w U_V integral_h^2R P(z) (T_air - T) dz
  Q_b     = 0 (no hay "fondo" separado en horizontal)

## 3. Vapor (z entre h y 2R): volúmenes finitos, forma conservativa
Ecuación continua (energía del vapor, con G(z) el flujo de masa ascendente en kg/s):
  d(rho h A)/dt + d(G h)/dz = d/dz(k A dT/dz) + (1 - eta_w) U_V P(z) (T_air - T)
Continuidad del vapor:
  d(rho A)/dt + dG/dz = 0,   con G(h) = B_L (todo lo que se evapora entra al vapor)
Restando h * continuidad se obtiene la forma en T que se implementa, celda j:
  rho_j cp_j V_j dT_j/dt = G_(j-1/2) [h(T_(j-1)) - h(T_j)] + F_(j+1/2) - F_(j-1/2)
                           + (1 - eta_w) U_V P_j (T_air - T_j)   [+ Q_roof en la última celda]
  F_f = k_f A(z_f) (T_(j+1) - T_j) / dz      (calor que baja por la cara f)
  F_(1/2) = Q_VL (gradiente de 2.º orden con T_sat, T_1, T_2);  F_(N+1/2) = 0 (A(2R) = 0)
  G_(1/2) = B_L;  G_(j+1/2) = G_(j-1/2) - d(rho_j V_j)/dt   (continuidad por celda)
- Advección upwind en entalpía (G >= 0 en todas las corridas; el código avisa si G < 0).
- V_j = integral de A(z) y P_j = integral de P(z) exactas por celda (sección 1).
- Grilla móvil: caras fijas en zeta = (z - h)/(2R - h); la cara f se mueve con
  zdot_f = (1 - zeta_f) dh/dt, dh/dt = (dV_L/dt)/A(h). G se mide relativo a la cara móvil.
- Propiedades del vapor locales por celda (rho, h, cp, k de CoolProp a P fija, tabuladas
  con splines; cp = dh/dT). Opción `propiedades='promedio'` (ponderadas por A) disponible.
- Opción `flujo_masa='uniforme'` (mdot = B_L (1 - rho_V_sat/rho_L) uniforme en el marco fijo):
  se conserva solo para comparar; no cierra el balance de energía (1,5 % de error, H2, eta_w = 0).
- Momentum: presión uniforme P (isobárico con venteo); la presión hidrostática del vapor
  y la caída de presión por la velocidad del vapor v = G/(rho A) son despreciables
  (v ~ 1e-6 a 1e-4 m/s). La ecuación de momentum se reduce a P = constante y la
  velocidad sale de la continuidad.

Forma dividida por rho cp A (solo para explicar; NO se implementa así, diverge en z = 2R):
  dT/dt = alpha [d2T/dz2 + (A'/A) dT/dz] - (G / (rho A)) dT/dz
          + (1 - eta_w) U_V (P/A) (T_air - T) / (rho cp)
  A'/A = (R - z) / (z (2R - z)),   P/A = R / (z (2R - z)) + 2 / L

## 4. BOG
  BOG = G en el techo = B_L - dm_V/dt,   m_V = suma_j rho_j V_j
  dm_V/dt = suma_j [ (drho/dT)_j V_j dT_j/dt + rho_j dV_j/dt ]   (exacto, sin diferencias finitas)
  BOR [%/día] = 100 * BOG * 86400 / m_L

## Integración en el tiempo
Sistema de EDO y = [V_L, T_1..T_N] integrado con scipy solve_ivp (BDF, rtol = 1e-8,
atol_T = 1e-6 K), jacobiano denso por diferencias finitas (B_L y Q_wi dependen de todas
las T). Malla por defecto: 40 celdas (convergencia: BOG cambia 4e-5 entre 80 y 160 celdas, caso 3).

## 5. Balances globales (verificación, error < 1 %)
- Masa: [m_L(0) + m_V(0)] - [m_L(t) + m_V(t)] = integral_0^t B dt.
- Energía (P y volumen constantes, dH = dU):
  H(t) - H(0) + integral_0^t B h_V(T_techo) dt = integral_0^t Q_total dt,
  con H = m_L h_L + integral rho h(T) A dz.

## 6. Límite vertical (caso base, regresión)
Con A(z) = pi d_i^2 / 4 constante y P(z) = pi d_o, las ecuaciones se reducen al
modelo de CryoEvap (rama main): S_wall = 4 U_V d_o / d_i^2 (T_air - T)(1 - eta_w).
En el caso LN2_small (eta_w = 0,963) el modo vertical reproduce CryoEvap con diferencias
< 1 % en BOG y T_v media (tests/test_limite_vertical.py, scripts/caso_base.py). Con
eta_w = 0 difieren ~20 % por diferencias de formulación de CryoEvap (velocidad con rho_sat,
término de grilla, Q_wi con T_v media, BOG por diferencias finitas).
