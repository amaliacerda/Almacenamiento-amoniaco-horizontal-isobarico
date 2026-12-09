
# Modelo físico-matemático y métodos numéricos

Este documento describe el modelo físico, matemático y numérico usado para simular la evaporación (BOG) de amoníaco líquido en un estanque cilíndrico horizontal desde una adaptación del código CryoEvap, desarrollado originalmente para estanques verticales.[README](README.md)

## 1. Descripción del modelo físico

### 1.1 Sistema

El sistema es un estanque cilíndrico horizontal de diámetro interior $D = 2R = 2{,}33$ m y largo $L = 11{,}14$ m, con tapas planas. Su volumen total, $V = 47{,}5$ m³, coincide con el de la ficha técnica del camión cisterna CIMC. El camión real transporta amoníaco presurizado; aquí se modela una versión hipotética refrigerada del mismo estanque. El NH₃ se almacena como líquido saturado a presión atmosférica ($p = 101\,325$ Pa), es decir, a $T_{sat} = 239{,}8$ K (≈ −33 °C), y el ambiente está a $T_{air} = 20$ °C.

El interior tiene dos zonas: amoníaco líquido en la parte inferior y vapor de amoníaco en la superior. Las separa una interfase a la altura $h$. La coordenada vertical $z$ se mide desde el fondo, así que el líquido ocupa $0 < z < h$ y el vapor ocupa $h < z < 2R$. La pared está aislada con 100 mm de poliuretano, con un coeficiente global $U = 0{,}2$ W m⁻² K⁻¹. A través de ella entra calor del ambiente. Ese calor evapora el líquido, y el vapor generado, el *boil-off gas* (BOG), sale por una válvula de venteo que mantiene constante la presión. Con el tiempo baja el nivel $h$ y cambia el perfil de temperatura del vapor, $T(z,t)$.

### 1.2 Fenómenos considerados

El primer fenómeno es la entrada de calor por la pared mojada, $Q_L$. Como el líquido está saturado, ese calor no lo calienta, lo evapora. El segundo es la entrada de calor por la pared seca, $Q_V$, que el modelo divide en dos partes con la fracción $\eta_w$. La fracción $\eta_w$ baja por la pared y llega a la interfase como $Q_{wi}$. El resto, $(1-\eta_w)Q_V$, calienta el vapor a la altura donde entra. Esta división se explica porque la pared conduce el calor mucho mejor que el vapor.

El tercer fenómeno es la evaporación en la interfase. Todo el calor que recibe el líquido se convierte en vapor a la tasa $\dot B_L$. El cuarto es la estratificación térmica del vapor: el vapor más caliente es menos denso y se acumula arriba, de modo que la temperatura varía mucho más en la vertical que en la horizontal. Por eso basta describir el vapor con una sola coordenada, $z$. Dentro del vapor actúan dos mecanismos de transporte. Uno es la conducción, que lleva calor desde las capas calientes superiores hacia las frías inferiores y, en la interfase, entrega al líquido el calor $Q_{VL}$. El otro es la advección: el vapor recién evaporado sube hacia el venteo con un flujo másico $G(z)$ y arrastra su entalpía.

Lo distinto con respecto al estanque vertical es la geometría. En un cilindro horizontal, el área de cada capa horizontal, $A(z)$, y la pared que la rodea, $P(z)$, cambian con la altura, mientras que en el vertical son constantes. Por eso el área de la interfase y la fracción de pared mojada dependen del nivel de llenado de forma no lineal (Figura 2).

### 1.3 Supuestos

**Presión constante.** La válvula de venteo deja salir el vapor de forma continua y mantiene la presión en $p = 101\,325$ Pa. Así la temperatura de saturación queda fija, y el problema es isobárico, como en los modelos de referencia de evaporación en estanques criogénicos (Huerta y Vesovic, 2019; Huerta et al., 2025).

**Líquido saturado y bien mezclado.** El líquido tiene una masa térmica muy grande y se mezcla por convección natural. A presión constante, su temperatura se mantiene en $T_{sat}(p)$, y todo el calor que recibe se usa en la evaporación y no en calentarlo (Huerta y Vesovic, 2019).

**Vapor unidimensional en $z$.** Como el vapor se estratifica, los gradientes horizontales de temperatura son despreciables frente a los verticales. Por eso se usa un perfil $T(z,t)$, igual que en el modelo de Huerta et al. (2025) y en CryoEvap (Huerta y Vesovic, 2025).

**Presión uniforme en el vapor.** La velocidad del vapor es muy baja, entre $10^{-6}$ y $10^{-4}$ m/s. Por eso las pérdidas por fricción y el peso de la columna de vapor no cambian la presión de forma apreciable. No se resuelve la ecuación de momentum, la velocidad se obtiene del balance de masa (Huerta et al., 2025).

**Fracción $\eta_w = 0{,}97$.** Del calor que entra por la pared seca, un 97 % se transfiere a la interfase. Es el valor del modelo de Huerta et al. (2025, sección 2.1.1), ajustado con datos experimentales.

**Tapas planas y pared delgada ($d_o = d_i$).** Con tapas planas, el volumen calculado coincide con el de la ficha técnica. Además, el espesor de la pared es pequeño frente al diámetro, así que se usa un mismo diámetro para el área interior y la exterior.

**Propiedades del vapor función solo de $T$.** A presión fija, la densidad $\rho$, la entalpía $h_V$, el calor específico $c_p$ y la conductividad $k$ dependen solo de la temperatura. Se obtienen de CoolProp (Bell et al., 2014).

**$U$ y $T_{air}$ constantes.** La aislación es de 100 mm de poliuretano, con $U = 0{,}2$ W m⁻² K⁻¹ (Lin et al., 2023). Se ignoran la radiación solar y el ciclo día/noche, así que la temperatura ambiente se considera constante.

## 2. Esquema físico

![Esquema físico del estanque horizontal](figs/fig00_esquema_fisico.png)

*Figura 1. Esquema físico del estanque cilíndrico horizontal con NH₃: flujos de energía ($Q_L$, $Q_{wi}$, $(1-\eta_w)Q_V$, $Q_{VL}$), de masa ($\dot B_L$, $G(z)$, $BOG$) y momentum ($p$ = cte, $v = G/(\rho A)$), con el volumen de control de una celda $j$ del vapor.*

La Figura 1 (`fig00_esquema_fisico`) muestra el corte transversal del estanque horizontal con los flujos de masa, energía y momentum. Los símbolos son los mismos que se definen en la sección 3.

Para la energía, las flechas exteriores representan el calor que entra desde el ambiente. Por la pared mojada entra $Q_L$, que va directo al líquido. Por la pared seca entra $Q_V$, que se divide en una fracción $\eta_w Q_V = Q_{wi}$, que baja por la pared hasta la interfase, y una fracción $(1-\eta_w)Q_V$, que calienta el vapor. Una flecha en la interfase indica el calor $Q_{VL}$ que el vapor caliente entrega al líquido por conducción. Un degradado de color en la zona de vapor muestra la estratificación, desde $T_{sat}$ en la interfase hasta el máximo en el techo.

Para la masa, la figura muestra la evaporación $\dot B_L$ en la interfase, el flujo másico de vapor $G(z)$ que asciende por el espacio de vapor y la salida del BOG por la válvula de venteo, donde $BOG = G(2R)$. Para el momentum, el esquema indica que la presión $p$ es uniforme y constante, y que la velocidad del vapor se obtiene como $v = G/(\rho A)$.

El recuadro ampliado muestra el volumen de control de una celda $j$ del vapor, entre las caras $z_{j-1/2}$ y $z_{j+1/2}$. Por la cara inferior entran el flujo másico $G_{j-1/2}$, con su entalpía, y el flujo de calor por conducción. Por la cara superior salen los mismos flujos. Por la pared lateral entra el aporte $(1-\eta_w)U_V P_j (T_{air}-T_j)$.

**Declaración de uso de IA:** La figura se generó con el script `scripts/esquema.py`, que se escribió con ayuda de IA generativa (Claude). El contenido físico, la nomenclatura y la revisión final son responsabilidad del autor.

## 3. Modelo matemático

### 3.1 Nomenclatura

| Símbolo | Significado | Unidad |
|---|---|---|
| $R$, $D$ | radio y diámetro interior del estanque | m |
| $L$ | largo del cilindro | m |
| $z$ | altura medida desde el fondo | m |
| $h$ | altura del líquido, es decir, posición de la interfase (no confundir con $h_V$) | m |
| $LF$ | nivel de llenado, $V_L/V$ | – |
| $p$ | presión del estanque | Pa |
| $w(z)$ | media cuerda de la sección circular a la altura $z$ | m |
| $A(z)$ | área de la capa horizontal a la altura $z$ | m² |
| $P(z)$ | área de pared por unidad de altura | m |
| $\varphi(z)$, $S(z)$ | medio ángulo del arco y área del segmento circular bajo $z$ | rad, m² |
| $V$, $V_L$ | volumen total y volumen de líquido | m³ |
| $A_{wet}$, $A_{dry}$ | área de pared mojada y seca | m² |
| $T$, $T_{sat}$, $T_{air}$ | temperatura del vapor, de saturación y del aire | K |
| $\rho$, $\rho_L$ | densidad del vapor y del líquido | kg m⁻³ |
| $h_V(T)$, $h_L$ | entalpía específica del vapor y del líquido | J kg⁻¹ |
| $\Delta h_{LV}$ | calor latente de vaporización | J kg⁻¹ |
| $c_p$, $k$ | calor específico y conductividad térmica del vapor | J kg⁻¹ K⁻¹, W m⁻¹ K⁻¹ |
| $U_L$, $U_V$ | coeficiente global de la pared mojada y de la seca | W m⁻² K⁻¹ |
| $\eta_w$ | fracción del calor de la pared seca que llega a la interfase | – |
| $Q_L$, $Q_{wi}$, $Q_{VL}$ | calor al líquido por la pared mojada, por la pared seca y desde el vapor | W |
| $G(z)$ | flujo másico de vapor que asciende por la altura $z$ | kg s⁻¹ |
| $\dot B_L$ | tasa de evaporación del líquido | kg s⁻¹ |
| $m_L$, $m_V$ | masa de líquido y de vapor | kg |
| $BOG$ | flujo de vapor que sale por el venteo | kg s⁻¹ |
| $BOR$ | BOG expresado como porcentaje del líquido por día | % d⁻¹ |

### 3.2 Geometría del estanque horizontal

La modificación central respecto a CryoEvap es la geometría. Al cortar la sección circular con una recta horizontal a la altura $z$, se obtiene una cuerda de largo $2w$. Por el teorema de Pitágoras,

$$
w(z) = \sqrt{R^2-(R-z)^2} = \sqrt{z(2R-z)} .
$$

La capa horizontal a esa altura es un rectángulo de ancho $2w$ y largo $L$, así que su área es $A(z) = 2Lw(z)$. Esta área vale cero en el fondo y en el techo, y alcanza su máximo, $2LR$, a media altura. En el estanque vertical, en cambio, el área es el círculo $\pi D^2/4$ en todas las alturas.

El medio ángulo del arco bajo la altura $z$ es $\varphi(z) = \arccos\!\left[(R-z)/R\right]$, y el área del segmento circular bajo $z$ es

$$
S(z) = R^2\left(\varphi - \sin\varphi\cos\varphi\right),
$$

de modo que el volumen de líquido es $V_L = L\,S(h)$. Como esta relación no se puede invertir de forma analítica, la altura $h$ se obtiene numéricamente a partir de $V_L$ con una búsqueda de raíz (método de Brent).

Al subir una altura $dz$, el manto curvo agrega un arco de largo $R\,dz/w$ a cada lado del corte, y cada una de las dos tapas planas agrega una franja de ancho $2w$. El área de pared por unidad de altura es entonces

$$
P(z) = \frac{2LR}{w(z)} + 4w(z).
$$

Cerca del fondo y del techo la pared es casi horizontal, así que $P \to \infty$ cuando $w \to 0$. Aun así, la integral de $P$ es finita, porque $d\varphi/dz = 1/w$ y $dS/dz = 2w$. Las áreas mojada y seca son

$$
A_{wet} = \int_0^h P\,dz = 2LR\,\varphi(h) + 2S(h), \qquad A_{dry} = 2\pi R L + 2\pi R^2 - A_{wet}.
$$

Con estas mismas expresiones cerradas se calculan el volumen y la pared de cada celda numérica (sección 4). Si $A$ y $P$ se toman constantes, se recupera la geometría vertical de CryoEvap. Por eso el mismo modelo sirve también para el caso base. La Figura 2 (`fig01`) compara cómo varían la fracción de pared mojada y el área de la interfase con el llenado en ambas orientaciones.

![Pared mojada y área de la interfase según el llenado](figs/fig01_geometria_pared_mojada.png)

*Figura 2. Fracción de pared mojada [–] y área de la interfase [m²] en función del llenado, para los estanques horizontal y vertical del caso de estudio.*

### 3.3 Balance del líquido

Como el líquido permanece a $T_{sat}$, su energía interna no cambia por temperatura, y todo el calor que recibe produce evaporación. La tasa de evaporación es

$$
\dot B_L = \frac{Q_L + Q_{wi} + Q_{VL}}{\Delta h_{LV}}, \qquad \frac{dV_L}{dt} = -\frac{\dot B_L}{\rho_L}.
$$

El calor por la pared mojada depende de la diferencia de temperatura entre el aire y el líquido, $Q_L = U_L A_{wet}(T_{air}-T_{sat})$. El calor que llega a la interfase desde la pared seca se calcula capa por capa con la temperatura local del vapor:

$$
Q_{wi} = \eta_w\,U_V \int_h^{2R} P(z)\,\left[T_{air}-T(z)\right]dz .
$$

CryoEvap evalúa este término con la temperatura media del vapor. Aquí, en cambio, se integra con la temperatura de cada altura. Por último, el calor que el vapor le transfiere al líquido por conducción a través de la interfase sigue la ley de Fourier:

$$
Q_{VL} = k\,A(h)\left.\frac{\partial T}{\partial z}\right|_{z=h}.
$$

La tasa $\dot B_L$ es, además, la entrada de masa al dominio del vapor.

### 3.4 Continuidad del vapor

La conservación de masa en el vapor, escrita en términos del flujo másico $G(z,t)$, es

$$
\frac{\partial(\rho A)}{\partial t} + \frac{\partial G}{\partial z} = 0 ,
$$

con la condición $G(h) = \dot B_L$ en la interfase: todo lo evaporado entra al vapor. La masa de una capa, $\rho A\,dz$, solo cambia si sale por arriba una cantidad distinta de la que entra por abajo. Por eso $G$ no es uniforme. Cuando una capa se calienta, su densidad baja y la masa que sobra sigue subiendo. En el estanque horizontal, además, el área de la capa cambia con la altura. Se usa $G$ en lugar de la velocidad porque así no aparece una división por $A$, que se anula en el techo. En el techo, $G(2R)$ es el flujo que sale por el venteo.

### 3.5 Energía del vapor y momentum

El balance de energía del vapor, por unidad de altura, es

$$
\frac{\partial(\rho h_V A)}{\partial t} + \frac{\partial (G h_V)}{\partial z}
= \frac{\partial}{\partial z}\!\left(k A \frac{\partial T}{\partial z}\right) + (1-\eta_w)\,U_V\,P(z)\,\left[T_{air}-T\right].
$$

El primer término es la acumulación de energía en la capa. El segundo es el transporte de entalpía por advección, debido al vapor que sube. El primer término del lado derecho es la conducción vertical. En el caso horizontal, el área $A(z)$ queda dentro de la derivada, mientras que en el vertical puede salir como constante. El último término es la fuente de calor desde la pared seca, que corresponde solo a la fracción $(1-\eta_w)$ y se distribuye según $P(z)$.

En cuanto al momentum, la velocidad del vapor es muy baja y la presión es constante, así que la ecuación de momentum se reduce a $\partial p/\partial z \approx 0$, es decir, $p$ = cte. No se resuelve como una ecuación aparte. La velocidad se calcula después con $v = G/(\rho A)$.

### 3.6 Relaciones constitutivas y propiedades

El intercambio de calor a través de la pared aislada se modela con un coeficiente global, $\dot Q = U A\,\Delta T$, que incluye la resistencia de la aislación. La conducción dentro del vapor sigue la ley de Fourier, $q = -k\,\partial T/\partial z$. A presión fija, las propiedades del vapor $\rho(T)$, $h_V(T)$ y $k(T)$ se obtienen de CoolProp (Bell et al., 2014). Se tabulan una sola vez y se suavizan con splines cúbicos. El calor específico se toma como la derivada del spline de entalpía, $c_p = dh_V/dT$, para que sea exactamente consistente con $h_V$ y el balance de energía cierre. En saturación se usan $T_{sat}(p)$, $\rho_L$, $h_L$ y $\Delta h_{LV} = h_V(T_{sat}) - h_L$. A diferencia de CryoEvap, que usa propiedades promediadas en todo el vapor, aquí cada nivel usa las propiedades de su propia temperatura.

### 3.7 Condiciones de borde e inicial

En la interfase se impone $T(h,t) = T_{sat}$, porque el vapor en contacto con el líquido está en equilibrio con él. En el techo, el flujo de calor por conducción es nulo. En el estanque horizontal esta condición aparece sola, porque $A(2R) = 0$ y no queda área por donde conducir. En el vertical corresponde al techo adiabático de CryoEvap. La condición inicial es $V_L(0) = LF\cdot V$, con todo el vapor a $T(z,0) = T_{sat}$.

### 3.8 BOG y BOR

El vapor que sale por el venteo es lo que se evapora menos lo que se acumula en el espacio de vapor:

$$
BOG = G(2R) = \dot B_L - \frac{dm_V}{dt}, \qquad m_V = \int_h^{2R}\rho\,A\,dz .
$$

La masa de vapor cambia por dos razones: el nivel baja y deja más volumen que llenar, y el vapor se calienta y su densidad disminuye. La métrica de rendimiento es la tasa de boil-off,

$$
BOR = 100\cdot\frac{BOG\cdot 86\,400}{m_L}, \qquad m_L = \rho_L V_L ,
$$

que expresa el porcentaje de líquido que se pierde por día. Como se normaliza por $m_L$, un estanque más lleno puede tener un BOR menor aunque su BOG en kg/h sea mayor.

## 4. Métodos numéricos

### 4.1 Código base

El modelo se construyó sobre CryoEvap: Huerta, F. y Vesovic, V. (2025). *CryoEvap: An open-source software to simulate the evaporation of cryogenic liquids in vertically orientated storage tanks*. SoftwareX. Repositorio: https://github.com/felipehuerta17/CryoEvap, rama `main`, commit `859e9ba`, licencia GPL-3.0. El paquete se instala sin modificar como dependencia. El código propio hereda de su clase `Tank` y reutiliza la clase `Cryogen`.

### 4.2 Cómo resuelve CryoEvap cada ecuación

En el código original (commit `859e9ba`), el balance del líquido se integra como una ecuación diferencial ordinaria para $V_L$, y el calor $Q_{wi}$ se evalúa con la temperatura media del vapor. La ecuación de energía del vapor se resuelve por el método de líneas con diferencias finitas, sobre 100 nodos equiespaciados en una coordenada normalizada entre 0 y 1, escalada por la altura de la zona seca. La conducción se discretiza con diferencias centradas de segundo orden y la advección con diferencias hacia atrás de primer orden (upwind). Las propiedades del vapor son promedios de todo el dominio, calculados con la regla de Simpson, y la velocidad del vapor se supone uniforme y se calcula con la densidad de saturación. En la interfase se impone $T = T_{sat}$, y en el techo una condición de Neumann o Robin mediante extrapolación de segundo orden. El sistema se integra en el tiempo con `solve_ivp` usando RK45 (explícito), con rtol = atol = $10^{-6}$, y el BOG se reconstruye después de la integración.

### 4.3 Implementación de la modificación

La modificación se implementó en una clase `HorizontalTank` que hereda de `Tank`. Conserva la interfaz de CryoEvap (`evaporate`, `data` y las rutinas de gráficos) y las propiedades de saturación, y reescribe la geometría y la ecuación del vapor. El cambio principal de método fue pasar de diferencias finitas a volúmenes finitos. Si se divide la ecuación de energía por $A(z)$, como se hace al aplicar diferencias finitas a la forma no conservativa, aparece $1/A$, que diverge en el techo. Con volúmenes finitos, el balance se escribe sobre celdas, y solo aparecen el volumen $V_j$ y el área de pared $P_j$ de cada celda, que son integrales finitas.

El espacio de vapor se divide en $N = 40$ celdas. Sus caras están fijas en la coordenada normalizada $\zeta = (z-h)/(2R-h)$, que vale 0 en la interfase y 1 en el techo. El volumen y el área de pared de la celda $j$ se calculan de forma exacta con las expresiones de la sección 3.2:

$$
V_j = L\left[S(z_{j+1/2}) - S(z_{j-1/2})\right], \qquad
P_j = 2LR\left[\varphi(z_{j+1/2})-\varphi(z_{j-1/2})\right] + 2\left[S(z_{j+1/2})-S(z_{j-1/2})\right].
$$

Como $h$ disminuye, la malla es móvil: en cada evaluación de las derivadas, todas las celdas se estiran, y la cara $f$ se desplaza con velocidad $\dot z_f = (1-\zeta_f)\,dh/dt$. Así, la cara de la interfase sigue al líquido y la del techo queda fija. El flujo másico se calcula en forma conservativa, de abajo hacia arriba, y se mide relativo a las caras móviles:

$$
G_{j+1/2} = G_{j-1/2} - \frac{d(\rho_j V_j)}{dt}, \qquad G_{1/2} = \dot B_L .
$$

La ecuación de energía de cada celda se escribe en función de la temperatura. Para eso se resta al balance de energía la ecuación de continuidad multiplicada por $h_{V,j}$, lo que da

$$
\rho_j c_{p,j} V_j \frac{dT_j}{dt} = G_{j-1/2}\left(h_{V,j-1} - h_{V,j}\right) + \left(kA\frac{\partial T}{\partial z}\right)_{j+1/2} - \left(kA\frac{\partial T}{\partial z}\right)_{j-1/2} + (1-\eta_w)\,U_V\,P_j\,(T_{air}-T_j).
$$

La advección se discretiza con un esquema upwind: como el vapor sube ($G \ge 0$), la entalpía que entra a la celda $j$ es la de la celda inferior, y para la primera celda es $h_V(T_{sat})$. El código emite un aviso si en algún momento $G < 0$, y en ninguna corrida ocurrió (columna `avisos_G_neg` = 0 en `tabla_conservacion.csv`). Los flujos de conducción en las caras interiores se calculan con la diferencia de temperatura entre centros de celdas vecinas. En el techo, el flujo es nulo porque $A(2R)=0$. En la interfase, el gradiente se aproxima con segundo orden, ajustando una parábola por $T_{sat}$, $T_1$ y $T_2$, cuyos centros están a las distancias $d_1$ y $d_2$ de la interfase:

$$
\left.\frac{\partial T}{\partial z}\right|_{h} \approx \frac{d_2^2\,(T_1-T_{sat}) - d_1^2\,(T_2-T_{sat})}{d_1 d_2\,(d_2-d_1)} .
$$

El sistema integrado en el tiempo es $\mathbf{y} = [V_L, T_1, \dots, T_N]$. La integral de $Q_{wi}$ se evalúa como la suma de $P_j(T_{air}-T_j)$ sobre todas las celdas.

### 4.4 Estabilidad, precisión y cambios al método original

La modificación causó varios problemas numéricos. La singularidad de $P(z)$ en el fondo y en el techo hacía que evaluar la pared en un punto diera infinito en la última celda. Se resolvió integrando $A$ y $P$ de forma exacta en cada celda. La división por $A$ en el techo se eliminó al pasar a volúmenes finitos.

El flujo másico uniforme de CryoEvap no era consistente con la geometría horizontal. En una prueba con hidrógeno y $\eta_w = 0$, el balance de energía tenía un error de 1,5 %. Al reemplazarlo por el $G(z)$ que sale de la continuidad local, el error bajó a ~$10^{-8}$.

El sistema resultó rígido (*stiff*). El tiempo característico de conducción en una celda, $\Delta z^2/\alpha$, es del orden de un minuto, mientras que la simulación dura hasta 200 h. Con un integrador explícito como RK45, los pasos de tiempo tendrían que ser diminutos. Por eso se cambió a BDF (implícito), con rtol = $10^{-8}$ y atol = $10^{-6}$ K. Como $\dot B_L$ depende de todas las temperaturas a través de $Q_{wi}$ y todas las celdas dependen de $\dot B_L$, el jacobiano es denso. Se calcula completo por diferencias finitas, y BDF lo reevalúa pocas veces. El esquema upwind de primer orden es estable mientras $G \ge 0$, condición que se verificó en todas las corridas. Para que el BOG no tenga ruido numérico, $dm_V/dt$ se calcula con las derivadas analíticas del sistema y no con diferencias finitas en el tiempo.

La precisión se evaluó de dos formas. Primero, con un estudio de convergencia de malla: el BOG cambia 0,004 % entre 80 y 160 celdas y 0,024 % entre 20 y 160 celdas (`tabla_malla.csv`), así que 40 celdas son suficientes. Segundo, con el cierre de los balances globales: en las 36 corridas, el error relativo de masa fue ≤ $1{,}5\cdot10^{-6}$ y el de energía ≤ $3{,}5\cdot10^{-7}$. Estos resultados muestran que la implementación es consistente, porque no crea ni pierde masa ni energía, pero no prueban por sí solos que la física sea correcta. La validez del modelo se respalda con la comparación contra CryoEvap en el límite vertical y con la verificación contra el caso horizontal de Wang y Mérida (2024).

## Referencias



- Bell, I. H., Wronski, J., Quoilin, S. y Lemort, V. (2014). Pure and pseudo-pure fluid thermophysical property evaluation and the open-source thermophysical property library CoolProp. *Industrial & Engineering Chemistry Research*, 53(6), 2498–2508. https://doi.org/10.1021/ie4033999
- Huerta, F., Tapia, I. y Vesovic, V. (2025). A 1-D model for the non-isobaric evaporation of cryogenic liquids in storage tanks. *Journal of Energy Storage*, 132, 117913.
- Huerta, F. y Vesovic, V. (2019). Analytical solutions for the isobaric evaporation of pure cryogens in storage tanks. *International Journal of Heat and Mass Transfer*, 143, 118536. https://doi.org/10.1016/j.ijheatmasstransfer.2019.118536
- Huerta, F. y Vesovic, V. (2025). CryoEvap: An open-source software to simulate the evaporation of cryogenic liquids in vertically orientated storage tanks. *SoftwareX*. https://www.sciencedirect.com/science/article/pii/S2352711025000664. Código: https://github.com/felipehuerta17/CryoEvap (rama `main`, commit `859e9ba`, GPL-3.0)
- Lin et al. (2023). *Polish Maritime Research*, 30(3), 22–34.
- Wang, Z. y Mérida, W. (2024). Thermal performance of cylindrical and spherical liquid hydrogen tanks. *International Journal of Hydrogen Energy*, 53, 667–683. https://doi.org/10.1016/j.ijhydene.2023.11.287
