# Observa Lab y sondas puente — auditoría y extensión
7 de diciembre de 2026. Investigación interna, no publicación.

## Reproducción
Python 3, solo biblioteca estándar. Desde esta carpeta:
    python auditar.py
Se verifican los 28 hashes internos de los tres originales, se ejecuta la
prueba original (5.000 casos y 144 controles de presupuestos), se recalculan
los residuos de las curvas archivadas y se generan los nuevos resultados.
La ejecución de referencia produjo el JSON incluido. El subproceso de
Python emitió un aviso del entorno de arranque ajeno al proyecto en stderr,
pero devolvió código 0 y un JSON idéntico al original.

## Georgia: alcance y resultado nuevo
Los archivos RAW originales y el binario DIFFaX no están incluidos en los
paquetes originales. No se repite aquí la generación de perfiles, la optimización
de las rejillas ni la decodificación RAW. Se usan las 2.101 observaciones y
los perfiles ajustados almacenados en anatasa/curvas.csv (10–52°), procedentes
según el original de la medida Georgia KGa-1b de 3.401 puntos. Las dos copias
del resultado TRF/BVLS son byte a byte idénticas: esto es lo que se comprobó,
no una nueva ejecución de ambos optimizadores.

Modelo nominal de anatasa, con 20–30° incluido. Perfiles de los candidatos
p=0,75 y p=1,00 ajustados en las 1.851 observaciones fuera de 42–47°.
Rwp: ajuste 57,516% vs 74,106%; reserva 71,544% vs 55,099%.
Los RMSE de esos mismos perfiles ponderados se distinguen de los obtenidos
por el ajuste no ponderado, que tiene otros parámetros y otro ganador.

Para datos y perfiles archivados (decimales tratados como racionales exactos),
pesos w_i=1/max(y_i,1) congelados, D(y)=sum w_i[(y_i-f_i)^2-(y_i-g_i)^2].
Entonces D(y+e)=D(y)+sum 2w_i(g_i-f_i)e_i. El radio de empate en la caja
|e_i|<=rho es |D|/sum |2w_i(g_i-f_i)|. Construimos el perturbador con el
signo opuesto a D y con los signos de los coeficientes: igualdad comprobada
con Fraction en los nueve bloques y en las dos zonas globales.
En reserva, radio 78,9985 cuentas; el empate mantiene todos los valores
positivos (mínimo 13,0015). En la zona de ajuste, el empate de caja libre
necesita 260,5575 cuentas, pero incluye intensidades negativas, por lo que
ese radio solo es cota inferior si se exige no negatividad.
La caja escalada por sqrt(y_i) da radio 5,20093 en reserva, como diagnóstico
numérico, no un número de desviaciones estándar calibradas. No se infiere
ruido real, significación estadística, homometría ni estructura verdadera.
El objetivo de ajuste se calcula con pesos congelados; si cambian los
pesos, se reajustan los perfiles o se imponen otras restricciones, cambia
la interpretación del radio.

Compromiso descriptivo: para cada candidato p, con W, cero y amplitudes
elegidos solo en ajuste, minimizar max(S_fit(p)/min S_fit -1,
S_test(p)/min S_test -1), usando la misma métrica por variante.
En las seis variantes con anatasa y 20–30° incluido, gana p=0,95;
peor exceso relativo 11,31–18,78%. Sin esa región, los compromisos de
las seis variantes son 0,60 o 0,90, con exceso <0,61%.
Esta selección utiliza la franja reservada retrospectivamente y no es
una nueva validación externa. Es una sugerencia de modelo de compromiso
dentro de la rejilla y de la métrica, no identificación de una estructura.

## Extensión de la frontera angular
Sea δ en (0,π] la distancia circular entre dos valores de la relación
objetivo. Las amplitudes A1,A2>0 son las mismas para ambas hipótesis y
conocidas, y la fase auxiliar es libre. Cada lectura es un complejo dentro
de un disco de radio ε_i centrado en el valor verdadero. La deriva
diferencial de la auxiliar pertenece a [-D,D] en cada mundo posible.
Si ε_i>=A_i, esa lectura puede ocultar cualquier diferencia de fase
(el cero está en todos los discos), y las hipótesis no son separables
garantizadamente. Para ε_i<A_i, sea α_i=asin(ε_i/A_i).
Dos discos de la misma lectura se solapan si y solo si la distancia
circular de sus centros es <=2α_i.
Si existe dato común, la desigualdad triangular circular aplicada a
la suma y a la diferencia de derivas implica δ<=2α1+2α2+2D.
Recíprocamente, si δ<=2D, ambas derivas pueden absorber δ; si no,
la diferencia de derivas absorbe 2D y la distancia restante δ-2D se
reparte en dos ángulos no negativos de cotas 2α1 y 2α2. La fase
auxiliar libre permite realizar ese reparto. Los puntos medios de las
dos cuerdas son un dato común a los dos mundos. Por tanto, la garantía
uniforme de separación equivale a α1+α2+D<δ/2; igualdad es ambigüedad.
Para un catálogo con amplitudes y cotas comunes se aplica a la mínima
separación circular entre hipótesis. No se prueba que los catálogos
cosmológicos concretos tengan esas amplitudes ni esa separación.

Comprobación numérica adicional, semilla 736204: 4.000 casos binarios,
4.000 ternarios, 4.000 cuaternarios y 4.000 con δ arbitrario. Se compara
la frontera con la minimización por bisección de las dos cuerdas.
La igualdad ternaria ε1/A1=ε2/A2=1/2 y D=0 tiene un test específico
a ambos lados. Los controles numéricos no sustituyen la prueba analítica.

## Coste
Si ε_i=κ/sqrt(N_i), con κ calibrado al mismo nivel de cobertura conjunto,
y la medición directa no deriva, el ínfimo directo es
κ²/(A_D² sin²(δ/2)). Para el puente, poniendo T=δ/2-D>0, se minimiza
c1/sin²(α)+c2/sin²(T-α), c_i=(κ/A_i)², 0<α<T.
La segunda derivada de csc²(α) es positiva en (0,π/2], así que hay
mínimo único; la condición es c1 cos(α)/sin³(α)=c2 cos(T-α)/sin³(T-α).
Se calcula por bisección. Si A1=A2=A, la simetría da α=T/2 y el ínfimo
del puente es 2κ²/[A² sin²(δ/4-D/2)]. Son ínfimos continuos; los
presupuestos enteros han de respetar la desigualdad estricta y los
costes de montaje no se incluyen.
Bajo la hipótesis ilustrativa A_D=r^6, A=r^3 t, sin deriva, el puente
es más barato si t>2 sqrt(2) cos(δ/4) r³. Binario: t>2r³;
ternario: t>sqrt(6)r³. Con r=t=0,65, el coste relativo puente/directa
pasa de 0,7140 (binario) a 1,0710 (ternario), 1,2189 (cuaternario).
No hay aún medidas reales de amplitud, error, deriva ni coste.

No se modificaron IAMath rc4, los repositorios ni Zenodo.
