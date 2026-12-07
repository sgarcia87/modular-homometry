# Cuándo compensa una sonda puente

Nota privada. Modelo matemático de dos candidatos separados por 180°
en una relación de fases, con amplitudes conocidas y error complejo
acotado. No es una medición ni una predicción de sensibilidad física.

## Qué miden 16 y 33
La relación objetivo es R = 2φ8+φ25−2φ0−φ41 (mod 2π).
- 16: (2φ8−φ0−φ16) + (φ16+φ25−φ0−φ41).
- 33: (φ8+φ25−φ0−φ33) + (φ33+φ8−φ0−φ41).

La auxiliar entra con signos opuestos. Una fase auxiliar constante,
aunque sea desconocida, se cancela; si se mide en momentos distintos,
queda la diferencia Δ. Consideramos |Δ| ≤ D. En 33 el orden elegido
hace que el primer término cambie entre los dos candidatos, no el segundo.
Si la fase individual de un término ya es conocida por otro medio,
se necesita una comparación distinta. Aquí solo la suma identifica al
candidato y variamos la fase auxiliar libremente.

## Frontera exacta
Las dos amplitudes son A1,A2>0; cada observación es un complejo situado
a distancia ≤ εi del punto verdadero de su círculo. Si εi≥Ai para
alguna i, no hay separación garantizada: esa lectura puede ser cero.
En otro caso, la separación está garantizada para todas las lecturas si y
solo si:

    asin(ε1/A1) + asin(ε2/A2) + D < π/2.

Demostración: dos discos de error se solapan si la cuerda entre sus
centros mide ≤2εi, equivalente a una separación angular ≤2 asin(εi/Ai).
El desfase entre las dos hipótesis de suma es π; diferencias de deriva
en los dos mundos compatibles pueden absorber hasta 2D. En cada ruta
la fase desconocida permite repartir el ángulo restante entre ambas
lecturas. Si la suma de las dos cotas angulares cubre ese resto, elige
ángulos dentro de cada cota que sumen el resto; los puntos medios de
las cuerdas son un dato común a las dos hipótesis. Si no alcanza, la
desigualdad triangular circular impide un dato común. La igualdad
ya admite solapamiento. La comprobación de 5.000 casos usa un cálculo
alternativo: minimización por bisección de las longitudes de las cuerdas.

## Coste calibrado, caso sin deriva
Si los radios de error escalan como εi = κ/√Ni con un κ común
(calibrado al mismo nivel de cobertura conjunto si es estadístico),
la condición sin deriva equivale a c1/N1+c2/N2<1 con ci=(κ/Ai)².
Por Cauchy, el ínfimo continuo del presupuesto del puente es
κ²(1/A1+1/A2)², y se alcanza como límite repartiendo N1:N2=1/A1:1/A2.
La comparación directa tiene umbral κ²/A_D². Los presupuestos reales
son enteros y deben quedar estrictamente por encima de la frontera;
se verifican 144 pares de coeficientes con aritmética racional.

Ejemplo ilustrativo de amplitud: cada carácter medido tiene amplitud
producto de los módulos de sus factores, incluidos los repetidos. Si
los módulos originales son r y el de la auxiliar t, A_D=r⁶ y A1=A2=r³t.
Con ese modelo el puente solo ahorra presupuesto si t>2r³. Con t=r:
- r=0,30: el presupuesto directo es 30,86 veces el del puente.
- r=0,80: el puente cuesta 1,64 veces la lectura directa.
- r=0,30, t=0,03: el puente cuesta 3,24 veces la directa.

Con iguales amplitudes en ambas ramas y D>0, la asignación óptima sigue
siendo equitativa: asin(κ/(A√N)) es convexa decreciente en su dominio.
El puente exige N_total>2κ²/[A² sin²(π/4−D/2)] para D<π/2.
Ejemplo r=t=0,65: sin deriva, el puente es ~1,40 veces más eficiente;
con una deriva auxiliar diferencial de alrededor de 16,6° pierde toda
la ventaja frente a una directa perfectamente estable.

Para decidir entre 16, 33 y directa en un montaje: medir las amplitudes
de los tres diseños, calibrar el error al mismo coste y cobertura, y
medir la deriva entre tomas. No elegir por el número de lecturas ni
modelar la deriva común como si fueran dos errores independientes.
No se incluyen visibilidades de un aparato, pérdidas ni costes de
generación/detección de los modos. No se afirma que el producto de
módulos describa necesariamente la amplitud medida en un montaje.

Reproducción: python verificar.py | diff - resultados.json
