

#  Modelamiento 1D en Estanques Cilíndricos Horizontales Isobáricos

Amalia Cerda
Procesamiento de Hidrógeno para Energía Sostenible IIQ3843 
9 de diciembre del 2026 
Proyecto 12



## Resultado principal


![BOR del estanque horizontal frente al vertical según el llenado](figs/fig03_bor_vs_lf_nh3.png)

*Figura 1. BOR [%/día] a 24 h en función del llenado para NH₃ a 101 325 Pa. Comparación entre estanque horizontal (caso nuevo) y vertical (caso base), con la diferencia relativa entre ambos.*

## 1. Tecnología e impacto en la transición energética

Estamos viviendo en una época donde es imprescindible comenzar una transición energética que busque la sostenibilidad en el largo plazo. Una de las maneras de lograr este objetivo es a través de energía renovable, sin embargo, debido a la variabilidad de su producción es necesario encontrar formas eficientes de almacenarla y exportarla. Una de las tecnologías que permite su almacenamiento y transporte es el hidrógeno verde, en Chile se ha potenciado su desarrollo debido a su alta capacidad de producción de energía renovable [7]. 

### 1.1 El amoníaco como portador de hidrógeno

Para poder transportar hidrógeno, es necesario pasarlo a fase líquida, donde se almacena como líquido criogénico a -253°C. En comparación, el amoníaco se necesita almacenar a -33°C [4]. Esta diferencia hace que el amoníaco sea una alternativa conveniente para almacenar hidrógeno. Además, tiene una mayor densidad volumétrica de hidrógeno que el mismo hidrógeno líquido [4].
El amoníaco representa un mercado mundial de alrededor de 55.000 millones de dólares al año [9], por lo tanto, la logística de su exportación es un mercado ampliamente investigado y utilizado.  

### 1.2 Almacenamiento refrigerado y pérdidas por evaporación

Al almacenar gases como líquidos existe un problema. Al entrar calor a través de las paredes del contenedor, el líquido se calienta y evapora, produciendo boil-off-gas (BOG). Este gas de evaporación significa tanto una pérdida de producto, como un riesgo a la seguridad, especialmente para el amoníaco, el cual es un gas tóxico. Por estas razones, existe una necesidad de predecir BOG y encontrar maneras de minimizarlo [1, 5]. 

### 1.3 Impacto en Chile

Chile al tener potencial de liderar el desarrollo de la producción de hidrógeno verde, necesita encontrar maneras de exportarlo disminuyendo costos y velando por la seguridad de las personas [7, 8]. El amoníaco puede ser un importante vector para llegar al objetivo de carbono neutralidad y la modelación del almacenamiento nos lleva un paso más cerca a la realidad. 

## 2. Brecha, modificación y resultado principal


### 2.1 Brecha en la literatura

Para la modelación de los estanques se ocupan principalmente tres metodologías; Modelos Termodinámicos de Parámetros Concentrados, Mecánica de Fluidos Computacional y Soluciones Analíticas y Modelos de Orden Reducido (1D) [1, 5, 6]. El último es el que tiene un menor trade-off entre precisión y tiempo de cálculo, permitiendo su aplicación instantánea. Asimismo, incluye gradientes térmicos encontrados a lo largo del tanque, lo que le da validez física.
Sin embargo, los modelos 1D disponibles son para estanques verticales [1, 3]. Para estanques horizontales existen estudios con otras metodologías [2, 6], pero no un modelo 1D que incluya el efecto del nivel de llenado. Esto no representa la realidad del transporte de amoníaco a través de camiones, ferrocarriles o barcos, donde su traslado es en tanques horizontales.

### 2.2 Modificación al código

Para la programación del modelo de tanque horizontal se usó como base el modelo de tanque vertical del código abierto CryoEvap [3].
En este tipo de tanque, todas las rebanadas horizontales tienen la misma área, simplificando el gradiente térmico y transferencia de calor del sistema. En un tanque horizontal, las rebanadas dependen de la altura del circulo, lo que cambia el nivel de llenado, que ya no es proporcional a la altura, el área de interfase líquido-vapor, y la fracción de pared mojada del tanque. 
Debido a la geometría del llenado tanque se implementaron las siguientes modificaciones al código. En primer lugar, se agregó la clase GeometriaHorizontal con tres funciones auxiliares que calculan, la media cuerda w(z), el ángulo phi(z) y el área del segmento circular S(z). De esta manera se puede calcular el área de las rebanadas horizontales A(z) y la pared por unidad de altura P(z). En segundo lugar, se incluyó la función h_desde_V, que encuentra la altura de llenado dependiendo de cuanto volumen va quedando a medida que se evapora el líquido, y así reacomodar las rebanadas en cada evaluación del sistema (malla móvil). Finalmente, se crearon las funciones integral_A e integral_P, que encuentran el área y la pared de cada rebanada de forma exacta. Esta última modificación se realiza porque la pared por unidad de altura se hace infinita en el fondo y en el techo, sin embargo, su integral es finita. 

El modelo completo, sus ecuaciones y los métodos numéricos están en [modelo.md](modelo.md). El código nuevo está en [src/horizontal/](src/horizontal/).

### 2.3 Resultado principal

Al analizar la Figura 1, frente a tanque vertical del mismo volumen, un tanque horizontal produce más BOR, siendo mayor la diferencia entre menor sea el nivel de llenado (un 10,9% más), mientras que para un nivel de llenado del 80%, se alcanza la menor diferencia relativa (3,9%). En ambos estanques el BOR disminuye al aumentar el llenado, lo que tiene un mínimo es la diferencia entre el horizontal y el vertical, no la pérdida. La diferencia se debe principalmente a que entra más calor al estanque horizontal (9,9% más con LF 0,1). Esto justifica la importancia de modelar la geometría horizontal, ya que suponer un estanque vertical subestima la pérdida por evaporación, sobre todo a bajo llenado. 

## 3. Resultados


### 3.1 Caso de estudio

El caso de estudio se basa en la ficha técnica del camión cisterna de amoníaco CIMC NTV9400GYQL [10]. El camión real transporta NH₃ presurizado a temperatura ambiente. Aquí se modela una versión hipotética refrigerada del mismo estanque, a presión atmosférica (101 325 Pa), con el amoníaco como líquido saturado a $T_{sat}$ = 239,8 K. Se usan tapas planas, así que el largo que reproduce el volumen de la ficha es $L = V/(\pi R^2)$ = 11,14 m. El caso base es un estanque vertical del mismo diámetro y volumen. En ambos casos se usa un coeficiente global $U$ = 0,2 W/m²/K, que equivale a una aislación de 100 mm de poliuretano [11], y una fracción $\eta_w$ = 0,97 del calor de la pared seca que llega a la interfase [1]. Cada caso se simula durante 200 h, y el BOR se reporta a las 24 h. Los parámetros completos se resumen en la siguiente tabla:


| Parámetro | Caso base (vertical) | Caso nuevo (horizontal) |
|---|---|---|
| Fluido y presión | NH₃, 101 325 Pa ($T_{sat}$ = 239,8 K) | NH₃, 101 325 Pa ($T_{sat}$ = 239,8 K) |
| Diámetro | 2,33 m | 2,33 m |
| Largo o altura | $H$ = 11,14 m | $L$ = 11,14 m (tapas planas) |
| Volumen | 47,5 m³ | 47,5 m³ (volumen efectivo de la ficha CIMC [10]) |
| $U$ | 0,2 W/m²/K | 0,2 W/m²/K |
| $T_{air}$ | 293,15 K | 293,15 K |
| $\eta_w$ | 0,97 | 0,97 |
| Llenados | 0,1 a 0,9 (paso 0,1) | 0,1 a 0,9 (paso 0,1) |
| Techo | Adiabático (convención de CryoEvap) | Sin techo plano (área nula en la cima) |

Parámetros en el código: [scripts/barrido.py](scripts/barrido.py)

```math
BOR\ [\%/\text{día}] = 100 \cdot \frac{BOG \cdot 86\,400}{m_L}
```

### 3.2 Caso base frente a caso nuevo

Como se discutió anteriormente, el tanque horizontal produce más BOR que el vertical en todos los niveles de llenado. La diferencia es de +10,9 % con LF 0,1, de +5,3 % con LF 0,5 y de +4,1 % con LF 0,9. La diferencia mínima, de 3,9 %, se alcanza con LF 0,8, y luego sube levemente hasta 4,1 % con LF 0,9.

En ambas orientaciones el BOR disminuye al aumentar el llenado. En el horizontal baja de 1,70 a 0,205 %/día, porque la masa de líquido $m_L$ crece mucho más que el BOG, que solo sube de 2,25 a 2,49 kg/h. Por ende, si se supone un estanque vertical, se subestiman las pérdidas, sobre todo a bajo llenado, lo que justifica el modelamiento de tanques horizontales.

| $LF$ | $BOR_V$ [%/día] | $BOR_H$ [%/día] | Diferencia [%] |
|---|---|---|---|
| 0,1 | 1,533 | 1,700 | +10,9 |
| 0,5 | 0,339 | 0,357 | +5,3 |
| 0,9 | 0,197 | 0,205 | +4,1 |

BOR a $t$ = 24 h. Diferencia = $100\,(BOR_H - BOR_V)/BOR_V$.

Datos: [figs/fig03_bor_vs_lf_nh3.csv](figs/fig03_bor_vs_lf_nh3.csv)

### 3.3 Origen de la diferencia


Al horizontal entra más calor porque el caso base vertical tiene el techo adiabático, siguiendo la convención de CryoEvap. Esos $\pi R^2$ = 4,26 m² de techo no reciben calor. El estanque horizontal, en cambio, recibe calor por toda su envolvente. Además se suma la distribución de la pared mojada. Con LF 0,1, el horizontal tiene mojada un 24 % de su pared y el vertical solo un 14 %, por lo que llega más calor directo al líquido ($Q_L$ = 233 W frente a 86 W). 

El área de la interfase del horizontal es mucho mayor (18,9 a 26,0 m², frente a 4,26 m² en el vertical), pero eso no cambia el BOR. El calor que el vapor le entrega al líquido por esa superficie, $Q_{VL}$, es de solo unos 3 W. Por último, el BOR por watt es casi igual en ambas orientaciones porque, con $\eta_w$ = 0,97, casi todo el calor que entra por la pared seca llega igualmente a la interfase y evapora líquido.

```math
\frac{BOR_H}{BOR_V} = \frac{Q_{in,H}}{Q_{in,V}} \cdot \frac{(BOR/Q_{in})_H}{(BOR/Q_{in})_V}
```

| $LF$ | $Q_{in,V}$ [W] | $Q_{in,H}$ [W] | Diferencia $Q_{in}$ [%] | Diferencia BOR por watt [%] | Diferencia BOR [%] |
|---|---|---|---|---|---|
| 0,1 | 794 | 873 | +9,9 | +0,8 | +10,9 |
| 0,5 | 880 | 924 | +5,0 | +0,2 | +5,3 |
| 0,9 | 914 | 953 | +4,3 | −0,2 | +4,1 |

NH₃ a $t$ = 24 h. $(1 + \Delta BOR) = (1 + \Delta Q_{in})(1 + \Delta BOR/W)$.

Datos: [figs/tabla_diferencias_base_vs_nuevo.csv](figs/tabla_diferencias_base_vs_nuevo.csv)

### 3.4 Transitorio y perfiles de temperatura

![BOR en el tiempo](figs/fig04_bor_vs_tiempo_nh3.png)

*Figura 2. BOR [%/día] en función del tiempo [h] para NH₃ en los estanques horizontal y vertical, con llenados de 0,1 a 0,9, durante 200 h.*


![Perfiles de temperatura del vapor](figs/fig05_perfiles_Tv_nh3.png)

*Figura 3. Perfil de temperatura del vapor [K] en función de la altura $z$ [m] en el estanque horizontal, para llenados de 0,3, 0,5 y 0,8, a las 1, 10, 50 y 200 h.*

En la Figura 2, el BOR comienza alto (1,95 %/día en $t$ = 0 para el horizontal con LF 0,1) y baja hasta cerca de 1,70 %/día a las 24 h. En ese período el vapor se calienta y guarda parte del calor que entra, en vez de usarlo todo para evaporar líquido. Después, con LF 0,1, el BOR vuelve a subir y llega a 1,92 %/día a las 200 h, porque la masa de líquido disminuye y el BOG se divide por un $m_L$ cada vez menor. Con LF 0,5 y 0,9, el BOR se mantiene casi constante, en torno a 0,36 y 0,21 %/día, respectivamente.

La Figura 3 muestra que el vapor se estratifica. Su temperatura es $T_{sat}$ = 239,8 K en la interfase y aumenta con la altura. A las 200 h, la temperatura en el techo llega a 248,8 K con LF 0,3, a 246,9 K con LF 0,5 y a 244,1 K con LF 0,8. A mayor llenado hay menos pared seca, así que el vapor recibe menos calor y queda más frío. El perfil se estabiliza en unas 10 h, con LF 0,5, el techo está a 246,5 K a las 10 h y a 246,9 K a las 200 h.

### 3.5 Análisis de sensibilidad

![Sensibilidad a U, η_w y T_air](figs/fig06_sensibilidad_nh3.png)

*Figura 4. BOR a 24 h en función del llenado en el estanque horizontal, variando $U$ (×0,5, ×1 y ×2), $\eta_w$ (0; 0,5 y 0,97) y $T_{air}$ (288,15; 293,15 y 303,15 K).*

El BOR es proporcional al coeficiente global $U$. Con LF 0,1 vale 0,87, 1,70 y 3,41 %/día para $U$ multiplicado por 0,5, 1 y 2, respectivamente. Por lo tanto, la aislación es la variable con mayor efecto sobre las pérdidas. El BOR también es proporcional a la diferencia $(T_{air} - T_{sat})$. Con LF 0,1, una temperatura ambiente de 288,15 K reduce el BOR en un 10 %, y una de 303,15 K lo aumenta en un 20 %. Esto significa que un camión que circula por el norte de Chile perdería más producto.

La fracción $\eta_w$ tiene un efecto importante. Con $\eta_w$ = 0, el BOR cae un 64 % con LF 0,1 (0,61 frente a 1,70 %/día) y un 17 % con LF 0,9. En ese caso, el calor de la pared seca queda en el vapor y sale con el BOG sin evaporar líquido. El efecto es mayor a bajo llenado porque hay más pared seca.



## 4. Conclusiones, limitaciones y trabajo futuro


### 4.1 Conclusiones

Se adaptó el código CryoEvap a un estanque cilíndrico horizontal. Para eso se incorporaron el área de capa $A(z)$ y la pared por unidad de altura $P(z)$ variables con la altura, una malla móvil y una formulación en volúmenes finitos. El código se verificó con un error de conservación menor que $10^{-5}$ % y con diferencias de hasta 0,16 % respecto a CryoEvap en modo vertical. Con el mismo volumen, el estanque horizontal tiene un BOR entre 4,1 y 10,9 % mayor que el vertical. Esa diferencia se debe a que entra más calor al estanque horizontal, no a un cambio en la forma en que se evapora el líquido. En ambas orientaciones el BOR baja al aumentar el llenado, y la diferencia entre horizontal y vertical es mayor a bajo llenado. Las variables que más afectan el BOR son $U$ y $T_{air}$, mientras que $\eta_w$ es importante sobre todo a bajo llenado.

### 4.2 Recomendaciones

Para estimar las pérdidas por evaporación en camiones o vagones cisterna, se recomienda usar el modelo horizontal, porque el vertical las subestima hasta en un 11 % aproximadamente. Como el BOR es proporcional a $U$, la medida más efectiva es mejorar la aislación. También conviene evitar los viajes con bajo llenado. Por último, en rutas del norte del país hay que considerar una pérdida mayor, ya que con una temperatura ambiente de 30 °C el BOR aumenta cerca de un 20 %.

### 4.3 Limitaciones

El caso estudiado es hipotético, el camión real transporta amoníaco presurizado, no refrigerado. El modelo trata el vapor en una dimensión, sin gradientes horizontales, y supone que el líquido está saturado y bien mezclado. Además, usa un valor fijo de $\eta_w$ que se obtuvo para estanques verticales. No se consideran la radiación solar, el movimiento del líquido durante el viaje (*sloshing*) ni la forma real de las tapas, que se modelaron planas. Finalmente, el trabajo de Wang y Mérida solo permite una verificación por balance de energía, porque su curva supera en un 30 % la cota energética. Falta, por lo tanto, una validación experimental en estanques horizontales.

### 4.4 Trabajo futuro

El siguiente paso es validar el modelo con datos experimentales de estanques horizontales, por ejemplo con nitrógeno líquido. También se puede extender al caso no isobárico, en el que el estanque se presuriza sin venteo, como en Huerta et al. (2025) [1]. Otras mejoras posibles son incluir tapas hemisféricas (el código ya tiene esa opción), la radiación solar y una temperatura ambiente que varíe durante el día. Por último, convendría estimar un valor de $\eta_w$ propio de la geometría horizontal.

## 5. Verificación



### 5.1 Conservación de masa y energía

Para verificar la conservación, se compara el cambio de masa y de energía dentro del estanque entre el inicio y el final de cada corrida con lo que salió como BOG y lo que entró como calor (ecuaciones más abajo). El error máximo fue de $1{,}5\cdot10^{-6}$ en masa y de $3{,}5\cdot10^{-7}$ en energía, muy por debajo del 1 % exigido. Esto muestra que el código es consistente, es decir, que no crea ni pierde masa ni energía. 

| Fluido | Orientación | $\varepsilon_m$ máximo | $\varepsilon_E$ máximo |
|---|---|---|---|
| NH₃ | Horizontal | 1,2·10⁻⁷ | 1,7·10⁻⁸ |
| NH₃ | Vertical | 1,5·10⁻⁶ | 2,1·10⁻⁷ |
| N₂ | Horizontal | 1,4·10⁻⁷ | 9,0·10⁻⁸ |
| N₂ | Vertical | 5,8·10⁻⁷ | 3,5·10⁻⁷ |

Máximo sobre los 9 llenados (LF 0,1 a 0,9) de cada combinación, 36 corridas en total. El mayor error ($1{,}5\cdot10^{-6}$ = 0,00015 %) está muy por debajo del 1 %.

```math
\varepsilon_m = \frac{\left| \left[m_L + m_V\right]_t - \left[m_L + m_V\right]_0 + \int_0^t BOG\, dt \right|}{\int_0^t BOG\, dt}
```

```math
\varepsilon_E = \frac{\left| H(t) - H(0) + \int_0^t BOG\, h_V(T_{techo})\, dt - \int_0^t Q_{in}\, dt \right|}{\int_0^t Q_{in}\, dt}
```

Resultados: [figs/tabla_conservacion.csv](figs/tabla_conservacion.csv) · código: [src/horizontal/balances.py](src/horizontal/balances.py) · prueba: [tests/test_conservacion.py](tests/test_conservacion.py)

### 5.2 Convergencia de malla

La convergencia de malla se evaluó en el caso horizontal con LF 0,3, usando 20, 40, 80 y 160 celdas. Respecto a la malla de 160 celdas, el BOG cambia un 0,024 % con 20 celdas y un 0,004 % con 80, y la temperatura del techo varía solo 0,18 K entre la malla más gruesa y la más fina. Por eso se usan 40 celdas, que difieren un 0,010 % de la solución con 160.

| Celdas | BOG a 24 h [kg/h] | BOG a 200 h [kg/h] | $T_{techo}$ a 200 h [K] | Diferencia BOG 24 h vs. 160 celdas [%] |
|---|---|---|---|---|
| 20 | 2,33943 | 2,33308 | 248,69 | 0,024 |
| 40 | 2,33976 | 2,33342 | 248,79 | 0,010 |
| 80 | 2,33992 | 2,33358 | 248,84 | 0,004 |
| 160 | 2,34001 | 2,33366 | 248,87 | — |

NH₃, horizontal, LF 0,3.

Resultados: [figs/tabla_malla.csv](figs/tabla_malla.csv) · prueba: [tests/test_convergencia_malla.py](tests/test_convergencia_malla.py)

### 5.3 Caso base frente a CryoEvap original

![CryoEvap original frente al código nuevo en modo vertical](figs/fig08_caso_base_cryoevap.png)

*Figura 5. BOG [g/h] y temperatura media del vapor [K] en función del tiempo [h] para el caso LN2_small de CryoEvap: CryoEvap original frente al código nuevo en modo vertical.*

Cuando $A$ y $P$ son constantes, el código nuevo se reduce a CryoEvap, y ese es el caso base. Con nitrógeno líquido (Figura 5), el BOG difiere un 6,6 % solo en $t$ = 0, porque el cálculo inicial es distinto en cada código. Desde el primer paso de tiempo, la diferencia es de 0,14 % o menos, y la de la temperatura media del vapor no supera el 0,05 %. Con NH₃ en el estanque vertical del caso de estudio, la diferencia es de 0,16 % como máximo (tabla siguiente). Con $\eta_w$ = 0, en cambio, los resultados difieren cerca de un 20 %. Esto se debe a diferencias de formulación: CryoEvap usa una velocidad del vapor uniforme y calcula $Q_{wi}$ con la temperatura media del vapor.

| $LF$ | BOG CryoEvap [kg/h] | BOG código nuevo [kg/h] | Diferencia [%] |
|---|---|---|---|
| 0,3 | 2,1708 | 2,1742 | 0,16 |
| 0,5 | 2,2768 | 2,2780 | 0,05 |
| 0,8 | 2,3740 | 2,3742 | 0,006 |

NH₃, estanque vertical del caso base, a 24 h. Con LN₂ (Figura 5). Diferencia de BOG de 6,6 % en $t$ = 0 y ≤ 0,14 % desde el primer paso de tiempo; diferencia de $T_{V,avg}$ ≤ 0,05 %.

Resultados con NH₃: [figs/tabla_caso_base_nh3.csv](figs/tabla_caso_base_nh3.csv) · script: [scripts/caso_base.py](scripts/caso_base.py) · prueba: [tests/test_limite_vertical.py](tests/test_limite_vertical.py)

### 5.4 Verificación por balance de energía con Wang y Mérida (2024)

![Verificación con hidrógeno frente a Wang y Mérida](figs/fig02_verificacion_balance_energia_h2.png)

*Figura 6. BOG [kg/h] en función del tiempo [h] para H₂ en el estanque de Wang y Mérida (2024): resultado del modelo, cota $Q/\Delta h_{LV}$ y curva digitalizada de la referencia.*


```math
BOG_{max} \approx \frac{Q_{total}}{\Delta h_{LV}} = \frac{q''\, S}{\Delta h_{LV}}
```

Por balance de energía, el BOG no puede superar el valor que se obtiene si todo el calor que entra evapora líquido: $Q/\Delta h_{LV}$ = 0,0645 kg/h. El modelo entrega entre 0,0623 y 0,0637 kg/h. La curva de Wang y Mérida, en cambio, está en torno a 0,084 kg/h, un 30 % sobre la cota, lo que no es físicamente consistente con sus propios datos de entrada. Por eso esta comparación se considera una verificación por balance de energía y no una validación. El modelo queda entre un 25 y un 26 % bajo la curva de la referencia.

| Magnitud | Valor |
|---|---|
| $BOG_{max}$ con $\Delta h_{LV}$ = 448,7 kJ/kg (CoolProp) | 0,0645 kg/h |
| BOG del modelo en régimen ($t$ ≥ 15 h) | 0,0623 a 0,0637 kg/h (1 a 3 % bajo $BOG_{max}$) |
| BOG de la curva de Wang y Mérida | ≈ 0,084 kg/h (30 % sobre $BOG_{max}$) |
| Modelo frente a la curva de Wang y Mérida | −25 % a −26 % |

H₂, estanque de la Tabla 3 de Wang y Mérida (2024): V = 4,89 m³, D = 1,676 m, L = 2,217 m, $q''$ = 0,5 W/m², LF 0,30, 101,3 kPa, 200 h.

Datos de la referencia: [data/Data_wang_merida.xlsx](data/Data_wang_merida.xlsx) · prueba: [tests/test_verificacion_balance_energia.py](tests/test_verificacion_balance_energia.py)

### 5.5 Otras verificaciones

Además, se hicieron otras verificaciones. Los calores calculados por el código se compararon con fórmulas cerradas, y se revisaron los casos límite $\eta_w$ = 0 y $\eta_w$ = 1. Las magnitudes geométricas ($A$, $P$, $V_L$ y $A_{wet}$) se compararon con sus fórmulas exactas. En total, los 84 tests del repositorio pasan.

Pruebas: [tests/test_verificacion_independiente.py](tests/test_verificacion_independiente.py) · [tests/test_geometria.py](tests/test_geometria.py) · [tests/test_sin_calor_al_vapor.py](tests/test_sin_calor_al_vapor.py)

## 6. Ejecución y reproducibilidad

<!-- Copiado del README actual. -->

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


## 7. Estructura del repositorio y código modificado

<!-- Copiado del README actual (criterio 7). -->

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

## 8. Referencias



1. Huerta, F., Tapia, I. y Vesovic, V. (2025). A 1-D model for the non-isobaric evaporation of cryogenic liquids in storage tanks. *Journal of Energy Storage*, 132, 117913.
2. Wang, Z. y Mérida, W. (2024). Thermal performance of cylindrical and spherical liquid hydrogen tanks. *International Journal of Hydrogen Energy*, 53, 667–683. https://doi.org/10.1016/j.ijhydene.2023.11.287
3. Huerta, F. y Vesovic, V. (2025). CryoEvap: An open-source software to simulate the evaporation of cryogenic liquids in vertically orientated storage tanks. *SoftwareX*. https://www.sciencedirect.com/science/article/pii/S2352711025000664. Código: https://github.com/felipehuerta17/CryoEvap
4. Aziz, M., Wijayanta, A. T. y Nandiyanto, A. B. D. (2020). Ammonia as effective hydrogen storage: A review on production, storage and utilization. *Energies*, 13(12), 3062. https://doi.org/10.3390/en13123062
5. Huerta, F. y Vesovic, V. (2019). Analytical solutions for the isobaric evaporation of pure cryogens in storage tanks. *International Journal of Heat and Mass Transfer*, 143, 118536. https://doi.org/10.1016/j.ijheatmasstransfer.2019.118536
6. Kim, M.-S. y Lee, J. H. (2026). Prediction of boil-off gas in cryogenic tanks using a multi-zone thermodynamic model: Filling height effects. *Cryogenics*, 155, 104256.
7. Ministerio de Energía de Chile. (s. f.). *Plan de Acción de Hidrógeno Verde*. Plataforma de Alianzas de los ODS, Naciones Unidas.
8. Recabarren Ortiz, C. (2026, 5 de marzo). Hidrógeno verde en Chile: meta de exportar 300 a 700 mil toneladas al año al 2035 llega con gremios en pausa y recortes de personal. *Redimin*.
9. *Industria del amoníaco: Estado actual y oportunidades para la descarbonización*. (2022, octubre).
10. CIMC. (s. f.). *Ficha técnica del semirremolque cisterna NTV9400GYQL* (diámetro 2330 mm, 47,5 m³ efectivos). https://auto-che.com/v/ntv/
11. Lin, Y., Lu, J., Li, B., Li, Y., & Yang, Q. (2023). Application of fuel cold energy in CO₂ BOG reliquefaction system on ammonia-powered CO₂ carrier. Polish Maritime Research, 30(3), 22–34. https://doi.org/10.2478/pomr-2023-0036

## 9. Licencia

GPL-3.0, ver [LICENSE](LICENSE). Código base: CryoEvap, https://github.com/felipehuerta17/CryoEvap (rama `main`, commit `859e9ba`), GPL-3.0.

## 10. Declaración de uso de IA



**Nombre:** [tu texto] · **Proyecto:** P12 · **Fecha:** 09-12-2026

- [ ] No usé IA en este proyecto.
- [x] Usé IA para escribir, depurar o modificar el código.
- [x] Usé IA para documentar el código (comentarios, docstrings, instrucciones de ejecución).
- [x] Usé IA para elaborar o mejorar figuras o el esquema físico.
- [x] Usé IA para mejorar la estructura o la redacción del texto (uso desaconsejado; detalle abajo).
- [x] Otro uso (detalle abajo).

| Herramienta (nombre y versión) | Para qué se usó | Archivos o secciones afectadas | Cómo verifiqué el resultado |
|---|---|---|---|
| Claude Opus 5.5 (Anthropic), en Claude Code | Escribir, depurar y modificar el código (modelo horizontal, scripts, tests) | `src/horizontal/`, `scripts/`, `tests/` | 84 tests con pytest; comparación con CryoEvap original (≤ 0,16 %); balances de masa y energía; revisión del código |
| Claude Opus 5.5 | Documentar el código: docstrings, comentarios, instrucciones de ejecución, resumen de las ecuaciones | Código, `docs/ecuaciones.md`, `figs/LEEME_CSV.md`, secciones 6 y 7 del README | Ejecución de los comandos; comparación con la literatura |
| Claude Opus 5.5 | Generar las figuras y el esquema físico (scripts de matplotlib) | `scripts/barrido.py`, `scripts/caso_base.py`, `scripts/esquema.py`, `figs/` | Revisión de ejes, unidades y valores contra los CSV |
| Claude Opus 5.5 | Plantillas de README.md y modelo.md ( ecuaciones y enlaces) y revisión contra la rúbrica | README.md, modelo.md | Revisión contra la rúbrica |
| Claude Opus 5.5 | Corrección de contenido en mi texto|  modelo.md | Comparación con los CSV y con el código |
| Claude Opus 5.5 | Explicación didáctica del modelo (`modelo_explicado.md`), que usé como base para redactar modelo.md | modelo.md | Contraste con el código y `docs/ecuaciones.md` |
| Claude Opus 5.5 | Orrtografía, inserción de figuras y tablas| README, modelo.md | Revisión de cada cambio |


Detalle del material generado con IA: [ia/README.md](ia/README.md)

**a) Prompts o conversaciones usados para lo que no es código (texto, figuras, esquema):** carpeta [ia/](ia/) (agentes, reporte de un agente y registro de decisiones) y conversaciones del proyecto de Claude [].

**b) Cómo usé la información entregada por la IA:** 

Durante el proyecto usé la información entregada por la IA principalmente como apoyo para comprender en profundidad los conceptos del modelo, como el balance de energía en el líquido saturado, la estratificación del vapor, las modificaciones geométricas necesarias para pasar de un estanque vertical a uno horizontal. Las explicaciones me sirvieron como material de estudio y las contrasté con los artículos de referencia y con el código de CryoEvap. En el caso del código, la IA generó la base del modelo horizontal, que se verificaron con los tests de conservación, la convergencia de malla y la comparación con CryoEvap en el límite vertical. También la usé para revisar el documento con la rúbrica, lo que me permitió corregir errores ortográficos, y para ordenar los resultados numéricos en tablas y notas a partir de los archivos CSV, comprobados para luego interpretarlos en el informe.


**c) Reflexión:** 

En mi opinión, el uso de la IA mejoró considerablemente la calidad del trabajo en comparación con una entrega hecha solo por mi cuenta. En particular, permitió desarrollar un código mucho más sofisticado de lo que habría logrado sola. En cuanto a precisión, los resultados numéricos fueron confiables, porque se verificaron con los balances de masa y energía, la convergencia de malla y la comparación con CryoEvap. Sin embargo, la exactitud de las interpretaciones físicas no siempre fue correcta, y las respuestas eran específicas solo cuando la pregunta lo era. Un ejemplo fue la explicación de por qué el estanque horizontal produce más BOR que el vertical. El caso base vertical se puede plantear de dos formas, y la IA mezcló las explicaciones que corresponden a cada una. Con techo adiabático, la diferencia se debe a que el vertical tiene menos superficie que recibe calor, así que le entra menos calor en total. Con un techo que sí recibe calor, en cambio, todo ese calor se queda en el vapor y sale por el venteo sin evaporar líquido, mientras que en el horizontal el 97 % del calor de la pared seca llega al líquido ($\eta_w$ = 0,97). En ese caso, el horizontal evapora más por cada watt que recibe. El error lo detecté al revisar el trabajo en un hilo nuevo, independiente de la conversación original, y lo corregí revisando manualmente los resultados, con ayuda de la IA original. Para el caso base definitivo se usó el techo adiabático. Esta experiencia me mostró que la IA es una herramienta muy útil, pero que sus explicaciones deben verificarse siempre con los datos y el criterio de uno.

Declaro que el texto de esta entrega es de mi autoría, que la información anterior es completa y veraz, y que puedo explicar todo el código entregado.

**Firma:** Amalia Cerda Murillo
