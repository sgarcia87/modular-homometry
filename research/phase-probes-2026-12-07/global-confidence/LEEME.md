# Selector global de sondas con confianza conjunta

2026-12-07 · Dirección: Sergi Garcia Mecinas; investigación asistida por herramientas de IA.

Extensión experimental del selector de sondas de fase. Conserva los modos
deterministas de incertidumbre acotada y añade modos gaussianos fijo y adaptativo.
No constituye validación experimental ni una demostración formal en Lean.

## Reproducción

Python 3, biblioteca estándar, sin NumPy ni SciPy para el nuevo selector.
En el ZIP autónomo, los directorios `bounded/` y `gaussian/` conservan las
fuentes previas; en GitHub, `global_selector.py` utiliza `../selector/` si
no existe `bounded/`.

```
python test_global.py
python global_selector.py solve ejemplo.json certificado.json
python global_selector.py verify ejemplo.json certificado.json
```

`bank.json` fija 98 solicitudes antes de la ejecución: 12 regresiones acotadas,
18 comparaciones de rutas, 36 catálogos fijos nuevos, 24 adaptativos nuevos y
8 controles especiales. Para ejecutar una solicitud individual, extraer su
campo `request` del banco a un archivo JSON. `certificates/` contiene los 98
registros (el test los regenera); `results.json` resume los resultados.
`verify` no ejecuta la búsqueda minimax ni el productor de testigos, aunque
recalibra el menú con las mismas funciones aritméticas del compilador.

## Contrato de entrada

Los niveles gaussianos declaran un radio angular entero en ticks, un riesgo
racional por acción, amplitud/ruido mediante SNR² exacta, y un máximo de
repeticiones. Se admiten lecturas directas y puentes de dos ramas de igual
coste unitario dentro de cada acción. `bridge_drift` es la deriva diferencial
máxima del puente, en ticks; la deriva entre fases latentes del modelo debe
seguir formando un bosque. La fase neta y la incidencia del puente son
premisas declaradas: no se deducen ni verifican relaciones espectrales físicas.
Cada acción gaussiana adquiere muestras nuevas; no se presume la reutilización
de las mismas muestras entre acciones. Una lectura puede reutilizarse
lógicamente en múltiples restricciones de fase de la red.

La calibración busca en una rejilla racional conservadora (z con paso 0,01;
cuantil chi-cuadrado de cuatro grados con paso 0,001). Los presupuestos de
repeticiones son enteros, con óptimo bajo estas desigualdades suficientes.
La cuantización del radio y la elección de niveles forman parte del menú;
por ejemplo, para 4 hipótesis equiespaciadas usamos 44,9°, no 45°, para
garantizar separación estricta de los arcos cerrados.

## Garantía global

Para una lectura directa con radio h <= 90°, se usa la proyección gaussiana:
P(error angular > h) <= k Phi(-sqrt(w) sin h), k=1 si h=90°, k=2 en otro caso.
Para el puente, H=h-D>0, w_i=N_i (A_i/sigma_i)^2; la energía mínima de fallo es

E=(S-sqrt(S²-4 w_1 w_2 sin²H))/2, S=w_1+w_2.

Se exige S>=2q y w_1 w_2 sin²H>=q(S-q), donde la cola chi²4 en q
está acotada por el riesgo asignado. Se emplean cotas racionales
conservadoras de sin² y de las colas. Véase `gaussian/LEEME.md` para
la demostración geométrica original. A presupuesto fijo el margen es
una cuadrática cóncava; su vértice, restringido al intervalo entero que
satisface S>=2q, permite encontrar el reparto suficiente más económico.

El plan fijo exige que la suma de riesgos de los niveles escogidos no
supere el riesgo global alpha, y que los arcos de todas las hipótesis
sean distinguibles en el modelo robusto. Por la cota de unión,
la probabilidad de salir de cualquiera de esos arcos es <= alpha.

Para una política adaptativa se conserva un estado de riesgo restante.
Cada acción se carga antes de observar. La suma de los riesgos de
las acciones de cualquier trayectoria compatible está acotada por alpha.
Suponiendo ruido fresco con las distribuciones declaradas condicionalmente
al historial y a las fases/derivas admisibles, la probabilidad condicional
de la primera violación de un arco en esa acción está acotada por su
riesgo. Sumando sobre las primeras violaciones (o tomando la esperanza
del riesgo acumulado hasta esa violación o terminación), la probabilidad
de cualquier fallo queda acotada por alpha. Sin violaciones, el árbol
robusto llega a la hipótesis correcta. Las observaciones incompatibles
con el árbol requieren abstenerse; se incluyen como posibles fallos.
No se afirma una probabilidad posterior bayesiana para una observación
concreta. No hace falta independencia entre los eventos de fallo de
distintas acciones para la cota de unión; sí se requieren las hipótesis
condicionales de calibración, y las dos ramas del puente deben tener ruido
gaussiano isotrópico independiente.

## Resultados

98/98 registros verificados: 12 regresiones deterministas sin cambios,
86 casos gaussianos contrastados por enumeración de diferencias de fase
o búsqueda sobre conjuntos explícitos de mundos. 362 mutaciones rechazadas.
21 controles de umbrales, 1.200 repartos y 200 presupuestos mínimos.

Ejemplo de cuatro hipótesis: con presupuesto de riesgo 1%, el plan fijo
cuesta 5 repeticiones y el adaptativo 2 (dos acciones de 0,5% cada una).
Si solo se permite 1% por acción, el mismo catálogo queda sin plan
certificable al 99%. Si solo se permite 0,5%, el adaptativo gana y el fijo
no puede seleccionar las tres sondas necesarias con ese presupuesto.
El control de fase compartida selecciona tres lecturas, no cuatro.
Estos son ejemplos sintéticos, no mejoras universales.

## Límites

La optimalidad corresponde al menú finito de niveles calibrados con
cotas suficientes y a las estrategias fijas o adaptativas discretizadas
que se han declarado. "Infeasible" significa que no hay estrategia
certificable en ese menú y con ese presupuesto, no imposibilidad
estadística universal. No se optimiza la probabilidad verdadera de
clasificación, ni la elección continua de riesgo/radio, ni el diseño
físico de modos. Los controles son internos. El selector no es un
servicio endurecido contra agotamiento de recursos. Se mantienen los
límites previos del modelo acotado: incidencias de grafo, deriva en
bosque, alfabeto finito para adaptación. No se cubren ruido correlacionado,
deriva no modelada, amplitudes estimadas ni incertidumbre de calibración.
El módulo estadístico original y los tests históricos se conservan,
pero las nuevas pruebas no repiten sus 1.620.000 realizaciones Monte Carlo.
