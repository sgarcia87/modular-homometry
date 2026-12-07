# Selector exacto de sondas bajo incertidumbre angular acotada

7 diciembre 2026. Investigación interna de IA_m / homometría matemática.
Dirección de investigación: Sergi Garcia Mecinas. Desarrollo asistido por IA.
No se afirma prioridad científica, validación instrumental ni viabilidad FLRW.
No modifica IA_m rc4, GitHub ni Zenodo.

## Resumen

El selector estudia un catálogo finito de hipótesis de fase, sondas permitidas
y niveles de coste/error declarados de antemano. Calcula un plan fijo de coste
mínimo que garantiza distinguirlas para **todas** las fases auxiliares y todos
los errores permitidos. También calcula un árbol adaptativo de coste minimax
para un alfabeto finito de intervalos de fase. Devuelve certificados positivos y
negativos; agotamiento del presupuesto de búsqueda no significa imposibilidad.

La parte nueva respecto a los paquetes originales es la optimización conjunta:
las lecturas pueden compartir fases auxiliares, costes de montaje y restricciones
de deriva. El resultado depende del catálogo, el menú y el modelo de ruido.
No basta con comprar por separado el mejor puente para cada relación.

## 1. Modelo exacto y supuestos

El círculo es R/TZ, con T ticks por vuelta. Se permite una fase continua;
los datos declarados (centros, cotas) son enteros en esa unidad. Para expresar
ángulos racionales se elige un denominador común. No se redondean los datos.
Cada hipótesis h da una fase conocida mu_e(h) para la parte original del carácter.
Una sonda e tiene incidencia entre dos nodos u,v (uno puede ser la referencia 0)
y centro angular mu_e(h)+theta_v-theta_u. La referencia theta_0=0 es fija.
Para sondas directas u=v=0. Cada nodo auxiliar tiene fase desconocida y libre
salvo las restricciones de deriva indicadas abajo. Se admite coeficiente ±1
de un auxiliar o una diferencia de dos auxiliares. No se admite un coeficiente
2 de un auxiliar ni una fila general con tres o más incidencias.

Una acción elige un nivel (c_e,r_e) de su menú. Coste c_e entero positivo,
radio angular r_e entero no negativo. La observación está en el arco cerrado
de radio r_e alrededor del centro. Si r_e >= T/2, no informa sobre la fase.
El mismo radio se aplica a todas las hipótesis. Los errores pueden ser
adversarios, conjuntamente cualquier elemento del producto de arcos.
No se supone independencia probabilística ni que repetir observaciones reduzca
un error determinista. Cada nivel debe tener una cota calibrada externamente.
Los costes de montaje (enteros no negativos) se pagan una vez si se utiliza
una sonda que los necesita. Cada sonda puede omitirse o usar exactamente un
nivel; no se presupone que cualquier número adicional de repeticiones esté
disponible fuera del menú. No se optimiza el diseño del aparato ni se infieren
amplitudes o costes experimentales.

Deriva: una arista (u,v,D) limita dist_T(theta_v-theta_u,0)<=D en cada mundo.
Las aristas de deriva forman un bosque. Por ejemplo, la misma auxiliar en
dos tomas puede representarse con dos nodos unidos por una arista D. La
estructura de deriva se declara de antemano y no cambia al elegir el orden
de las acciones. Restricciones temporales, deriva dependiente de la acción y
ruido correlacionado más general no están implementados. Los ciclos de las
sondas de observación sí están permitidos.

## 2. Teorema de colisión por diferencias de fase

Para un plan fijo P y dos hipótesis i,j, sean d_v=theta_v(i)-theta_v(j)
módulo T. Hay una misma observación compatible con ambos mundos si y solo si
existe d con d_0=0 que satisface:

    dist_T(d_v-d_u, mu_e(j)-mu_e(i)) <= 2 r_e       (e seleccionado)
    dist_T(d_v-d_u, 0) <= 2 D                     (aristas de deriva)

Necesidad: cada centro está a distancia <=r_e de la observación común, y
la desigualdad triangular da la primera condición. Aplicada a las derivas
de los dos mundos da la segunda.

Suficiencia: en cada componente del bosque, elija una raíz (0 si pertenece a
ella). Asigne las fases de las dos raíces como +d_raiz/2 y -d_raiz/2,
con representantes reales; en la componente anclada use cero. Recorra las
aristas. Para cada diferencia d_v-d_u elija el representante delta más
corto; |delta|<=2D. Incremente las fases de los mundos en +delta/2 y
-delta/2 respectivamente. El bosque garantiza que no hay dos asignaciones
contradictorias al mismo nodo. Así se realiza d y las derivas individuales
satisfacen sus cotas. En cada observación, los centros distan <=2r_e;
el punto medio de un arco geodésico entre ambos es una observación común.
Se elige uno por sonda. Esto realiza simultáneamente todas las lecturas.

Si se declara una medición de argumento de un complejo de amplitud A y
error de disco epsilon<A, el radio angular es asin(epsilon/A). Para dos
mundos con igual amplitud, también se obtiene el mismo criterio de colisión
de discos por la cuerda. El programa general recibe cotas angulares exactas,
no calcula asin ni redondea una frontera irracional. Si se usa una cota
racional exterior conservadora, su óptimo se refiere a esa cota, no
necesariamente al disco original. Diferencias de amplitud entre hipótesis,
información adicional del módulo y lecturas sin argumento quedan fuera.

El plan distingue todas las hipótesis exactamente cuando ninguna pareja
tiene una solución del sistema anterior. Esto no equivale a recuperar toda
la relación de fase ni a identificar una fase continua arbitraria fuera del
catálogo.

## 3. Factibilidad exacta, y certificados

Cada arco de diferencia puede escribirse como la unión finita de intervalos

    c-r+kT <= d_v-d_u <= c+r+kT,

considerando representantes en [0,T] y todos los k que intersectan [-T,T].
Un arco de radio >=T/2 es universal. Para cada combinación de levantamientos,
el sistema se convierte en restricciones de diferencias x_v-x_u<=w, con
pesos enteros. Existe solución real si y solo si el grafo no tiene ciclo
dirigido de peso negativo. Necesidad: sumar las desigualdades del ciclo.
Suficiencia: las distancias mínimas desde una superfuente forman un potencial
factible entero. Las cotas x_v-x_0 en [0,T] fijan los representantes.
Restar el potencial de la referencia y reducir módulo T conserva los arcos.

Por tanto, los ticks no son una aproximación de las fases desconocidas:
si hay solución real, existe un testigo entero. El algoritmo enumera todos
los levantamientos y utiliza Bellman-Ford para descartar prefijos imposibles.

* Suficiencia de un plan: para cada pareja se entrega un árbol que recorre
  todos los levantamientos relevantes y termina en ciclos negativos explícitos.
  El verificador comprueba aristas, suma y cobertura de ramas; no vuelve a
  llamar a Bellman-Ford.
* Optimalidad: para cada plan estrictamente más barato se entrega una pareja
  y un potencial entero que realiza un solapamiento. El verificador exige la
  cobertura exacta de todo el conjunto de planes de menor coste.
* Imposibilidad: el certificado incluye una colisión por cada plan del menú.
* En `realize_pair` se convierten los testigos de diferencia en dos mundos
  reales y observaciones comunes (medio tick / cuarto de tick). No se
  necesita que las fases físicas de cada mundo sean enteras.

El coste es exacto dentro del menú y no se prometen métodos polinómicos.
El máximo predeterminado es 250.000 planes. Si se excede, la interfaz no
devuelve una supuesta prueba de imposibilidad. No hay un límite completo
de tiempo o memoria para todas las entradas; prototipo de investigación.

### Por qué NO admitimos ciclos en la deriva

Contraejemplo exacto: T=12, nodos 0,1,2 y tres derivas circulares con D=2,
en el triángulo 0->1->2->0. d=(0,4,8) cumple las tres cotas duplicadas.
Pero en cada mundo la suma de los tres incrementos orientados en [-2,2]
es múltiplo de 12 y pertenece a [-6,6], luego es cero. Para realizar d,
la diferencia de los incrementos de cada arista tendría que ser +4:
su suma sería 12, contradicción. La duplicación de cotas por arista
no basta. El programa rechaza este modelo. El control de dos mundos
sobre 61 asignaciones de medio tick por mundo también lo detecta.
Este contraejemplo no prohíbe ciclos de OBSERVACIÓN.

## 4. Adaptividad: garantía exacta para un alfabeto finito

Se declaran B intervalos cerrados de igual anchura T/B, con T divisible
por 2B. Si la lectura está en un extremo común, cualquiera de los dos
intervalos puede ser comunicado. La lectura del intervalo b impone
que el centro verdadero esté en ese arco expandido por r_e: es otra
restricción de diferencia circular con extremos enteros. Para cada
historia y cada hipótesis, la factibilidad real vuelve a ser equivalente
a la existencia de un punto entero. Enumerar esos puntos por hipótesis
representa exactamente todos los historiales posibles, aunque la fase
física sea continua.

Un estado conserva los mundos compatibles con la historia y las sondas
ya usadas. Si queda una hipótesis, coste 0. En otro caso:

    V(S,U)=min_{a disponible} [coste(a,U)+max_{b compatible} V(S_ab,U+a)].

La disponibilidad impide repetir una sonda a otro nivel. El coste cobra
montajes aún no usados. No se utiliza una distribución a priori. Si no
queda ninguna estrategia que distinga, el valor es infinito. La recursión
termina porque cada acción elimina una sonda del menú.

El certificado superior contiene un árbol de decisión que cubre TODOS
los intervalos posibles en cada nodo, con hojas de una sola hipótesis.
El certificado inferior, para presupuesto V-1, enumera todas las acciones
asequibles y aporta una respuesta compatible en la que el presupuesto
restante no basta. Para imposibilidad usa el coste máximo del menú.
Se comprueba el árbol sin invocar la optimización. Se ha comparado con
una referencia independiente basada en historias y búsqueda de presupuesto,
en lugar del DP de conjuntos de bits.

Límites: 100.000 candidatos de mundo antes de filtrado y 250.000 estados
de la búsqueda principal. No se afirma optimalidad de una estrategia
adaptativa con lectura continua de precisión arbitraria; se prueba
optimalidad para el alfabeto declarado. La comparación fija/adaptativa usa
el MISMO alfabeto. Los planes fijos con fase continua pueden costar menos
que los de fase agrupada. La búsqueda de un plan fijo binned usada en los
controles es exhaustiva y no tiene un límite propio de estados.

## 5. Resultados de los catálogos históricos

Fuente: los ZIP originales conservados en `originales`, verificados por sus
manifiestos. `extension_anterior.md` conserva la nota anterior (incluida
la parte cristalográfica, que no se vuelve a estudiar aquí).

El catálogo binario original tiene frecuencias (0,8,13,18,21,25,27,36,41,42).
Las dos hipótesis son la fase nula y el giro de pi del canal 25. Se examinan
todos los pares de multisets con igual suma a orden tres sobre los canales
originales, y las relaciones de orden dos con una sola ocurrencia de una
auxiliar dentro de banda (coeficiente ±1). Se encuentran 51 relaciones
directas separadoras y 32 de 33 auxiliares que tienen lecturas de ambas
paridades; el modo 3 solo tiene una paridad. Cualquier auxiliar con ambas
paridades permite separar las dos hipótesis con dos lecturas exactas.
Esto no significa que reconstruya específicamente la relación R; el
resultado previo de 16 y 33 se refiere a esa relación concreta.

En el caso binario estático, con grupos de auxiliares independientes y
solo esas incidencias, cualquier plan ambiguo en cada grupo es ambiguo
conjuntamente. Dentro de un grupo se orientan las incidencias con signo +1.
Los arcos de diferencia tienen centro 0 o T/2. Entre arcos de igual centro
solo importa el más estrecho; por tanto basta una lectura por paridad.
Esto justifica el barrido global de los 33 modos sin enumerar el producto
gigantesco de todos los niveles. No incluye sondas entre distintas
auxiliares ni coeficientes ±2, que quedan fuera de ese barrido especial.

Con epsilon=kappa/sqrt(N), sin deriva y dos hipótesis antipodales, el
criterio directo es N>c_D y el del puente c1/N1+c2/N2<1, donde
c_i=(kappa/A_i)^2. `select_binary_repetitions` usa Fraction; para N1 fijo,
el menor N2 es floor(c2/(1-c1/N1))+1, N1>c1. Costes por repetición y
montaje enteros. Una asignación factible inicial acota la enumeración.
La comprobación independiente descarta todas las asignaciones del
presupuesto inmediatamente inferior, lo que excluye todos los inferiores
por monotonicidad. En el barrido global con igual coste por repetición,
elegir la máxima amplitud de cada paridad es dominante.

Escenarios ILUSTRATIVOS: amplitud producto de módulos de factores,
incluidos repetidos, y kappa=1; ninguna cifra procede del instrumento.

| Calibración sintética | Directa óptima | Mejor puente |
|---|---:|---:|
| Todos los módulos 13/20 | 176 | 126 (empate de 32 auxiliares) |
| Módulos heterogéneos 0,5 a 0,9; montaje=2 | 10 | 22 (modos 10,33,35) |
| Como uniforme, pero módulos 16 y 33 = 1/20 | 176 | 126 (otros 30 modos) |

En el tercer caso, cada uno de 16 y 33 cuesta 21.215 repeticiones.
En el segundo el selector elige una relación directa entre las 51
admisibles; no es necesariamente la relación R que motivó el estudio.
El coste es un índice del modelo ilustrativo, no tiempo de laboratorio.

Con otro menú angular de costes enteros (grados), la deriva cambia la
decisión: (D16,D33)=(0,0) -> puente16, coste7; (10,0) -> puente33,
coste9; (45,30) -> directa, coste11. En los dos catálogos ternarios de
la nota original, el menú ilustrativo de la directa y un puente da coste11, usando
una lectura de radio30 grados y otra de radio18 grados. Dos lecturas
de radio30 grados se tocan en la frontera60 y no garantizan separación.

## 6. Ejemplos conjuntos y límites de información

* `shared_reading`: cuatro hipótesis con dos bits, un modo auxiliar 2 y
  tres relaciones de orden dos. Reutilizar 2+0=1+1 en los otros dos
  puentes da coste3, frente a 4 si se compran dos puentes por separado
  o las dos directas del menú. El óptimo conjunto está certificado.
  Frecuencias originales sintéticas (0,1,3,4,5,6); no se sostiene que
  sean invisibles a todas las relaciones fuera del menú.
* `three_edge_cycle`: las tres lecturas de coste1 completan un ciclo
  entre dos auxiliares; cualquier subplan de coste menor es ambiguo.
  La directa cuesta4. Con fase continua gana el ciclo; con seis
  intervalos de 60 grados, gana la directa de coste4. No se confunde
  esa pérdida de resolución con una pérdida de optimalidad.
* `adaptive_four`: cuatro hipótesis. Tres sondas binarias directas:
  A separa los dos pares; B separa solo el primer par; C solo el
  segundo. Las tres son necesarias en cualquier plan fijo (coste3).
  Medir A y luego B o C según el resultado reduce el peor coste a2.
  Comparación sobre seis intervalos en ambas estrategias.
* `boundary_touch`: 40+40+10=90 grados, dos hipótesis antipodales.
  El plan no garantiza separar. Se conserva un ejemplo explícito de
  dos fases y observaciones compartidas en `certificados.json`.

## 7. Validación

Semilla 736205, banco sintético diseñado por el mismo autor asistente,
no evaluación ciega externa. El oráculo exhaustivo de restricciones
circulares usa una implementación separada del predicado de arcos y
enumeración de puntos, sin el solucionador por ciclos negativos.

- 1.200 sistemas circulares arbitrarios: 651 factibles, 549 incompatibles.
  Coincidencia 1.200/1.200 con enumeración y certificados verificados.
- 100 comparaciones entre dos mundos completos (medio tick, drift bosque):
  coincidencia con el criterio de diferencias; se comprueban testigos reales.
- 60 catálogos fijos aleatorios: 36 óptimos finitos, 24 imposibles; todos
  coinciden con enumeración independiente de planes y máscaras de colisión.
  745 testigos de planes más baratos se realizan en dos mundos.
- 24 juegos adaptativos aleatorios: 6 óptimos finitos, 18 imposibles; todos
  coinciden con una referencia por historias. En estos 24 no aparece
  ventaja adaptativa estricta; el caso construido sí demuestra posibilidad.
- 200 controles de presupuestos enteros binarios, con costes asimétricos.
- 12 mutaciones de certificados rechazadas; 3 límites de presupuesto
  rechazados sin confundir agotamiento con imposibilidad.
- Nueve ejemplos fijos (incluidos los históricos) y tres adaptativos,
  12/12 ejecuciones CLI con certificado separado y revalidación; intento
  de usar un certificado en otro problema rechazado.
- Contraejemplo de deriva cíclica reproducido y rechazado por la validación.

Las demostraciones son analíticas. Los certificados son comprobables
por aritmética exacta Python; no se ha formalizado el verificador en Lean
ni se han establecido garantías de un servicio expuesto a entradas hostiles.
La comparación de referencias es interna. No se vuelve a ejecutar
DIFFaX, no se estudia el catálogo FLRW, no se hacen predicciones físicas.

## 8. Reproducción

Python 3 y biblioteca estándar, sin NumPy/SymPy ni acceso a red.

    sha256sum -c SHA256SUMS
    python -S -B test_selector.py
    python -S -B reproducir_cli.py
    python -S -B catalog_scan.py

Las dos primeras ejecuciones de pruebas regeneran resultados, certificados
y tiempos; el tiempo varía por máquina. Verificar manifiesto antes de
regenerarlos. `-S` evita avisos de inicio ajenos al proyecto.
Para una solicitud concreta:

    python -S -B cli.py solve instancias/binary_stable16.json /tmp/sol.json
    python -S -B cli.py verify instancias/binary_stable16.json /tmp/sol.json

El SHA-256 canónico vincula el certificado a la solicitud suministrada
por separado, incluido el alfabeto. JSON duplicado, NaN y los coeficientes
flotantes en las restricciones enteras no son aceptados. La interfaz
distingue certificado verificado, rechazado, o entrada/límite no verificado.
La etiqueta `infeasible` es imposibilidad dentro del modelo/menú y exige
su propia prueba de colisión completa. No significa imposibilidad física.

Archivos centrales: `selector.py`, `adaptive.py`, `examples.py`,
`catalog_scan.py`, `test_selector.py`, `cli.py`, `resultados.json`,
`certificados.json`, instancias y certificados individuales.

## 9. Siguiente paso

Antes de incorporar al repositorio, revisar matemáticamente el criterio,
probar un banco externo y elegir si extender el modelo a filas enteras
generales o a deriva cíclica (requiere modelar los dos mundos con
restricciones conjuntas; no duplicar arcos). Para uso experimental se
necesitan amplitudes/errores y deriva realmente calibrados. La optimización
de las sondas puente y el diagnóstico de estabilidad de Observa Lab son
líneas distintas; no se modifican los resultados de la otra.
