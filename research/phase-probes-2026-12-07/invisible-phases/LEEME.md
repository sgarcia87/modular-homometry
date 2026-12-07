# Ambigüedad discreta de fase y modos auxiliares

Estudio exacto de frecuencias sintéticas en el modelo de promediado
dual de https://github.com/sgarcia87/cosmological-homometry (sección 5.1).
No se afirma que estas fases estén realizadas por su catálogo FLRW,
que las coherencias sean experimentalmente medibles ni que esto sea
un resultado de prioridad. Los offsets enteros se pueden desplazar
por una constante positiva y escalar uniformemente.

## Qué hace invisible una diferencia

Las coherencias a un orden dado comparan ocupaciones a,b con la misma
suma y frecuencia total. Cada diferencia k=a−b mide exp(i k·phi).
Las relaciones observadas generan un retículo L. El grupo exacto de
comparaciones permitidas es K={k entero: sum(k)=0, offsets·k=0}.
Toda relación de K se realiza a algún orden: separar partes positiva
y negativa de k. A rango máximo, K/L es finito. Sus caracteres dan
las ambigüedades discretas después de descontar fase común y retardo.
La forma normal de Smith en el espacio entero da el índice: K está
saturado, pues es el núcleo de una matriz entera, y es la saturación
de L cuando el rango coincide.

La lista (0,8,13,18,21,25,27,36,41,42) tenía índice 2 pese a su rango
máximo. Ahora se añadió un control diferente, índice **3** a dos pares:
(0,2,5,8,10,14,16,28,29,36,46,53,54). Las alternativas invisibles
incluyen giros de ±120° en los múltiplos indicados por el vector de
fase módulo 3 del JSON, no un giro uniforme ni simplemente un giro
aislado. La relación 5+8+16=0+0+29 detecta ambas alternativas. A tres
pares el índice pasa a 1. Un segundo testigo de índice 3 se reproduce.
La búsqueda dirigida es exploratoria: no clasifica todos los índices.

## Cómo repararlo sin subir a tres pares

En el primer catálogo, la relación que faltaba se puede recomponer
con una frecuencia auxiliar 16:

    8+8 = 0+16
    16+25 = 0+41

Cada una se lee en el sector de dos pares. Multiplicar los caracteres
cancela la fase desconocida del modo 16. Recuperamos
8+8+25=0+0+41 sin calibrar esa fase. Se necesita que las coherencias
implicadas sean accesibles y que sus amplitudes no se anulen.
A orden dos, un auxiliar es mínimo entre los rediseños que conservan
los diez canales y no cambian el tipo de observación: cero no basta;
16 basta. De los 33 offsets enteros nuevos dentro de la banda original,
32 reparan; 3 no. Se elimina el auxiliar **sobre los enteros** con
una transformación de Bézout de determinante uno, antes de calcular
el índice sobre los canales antiguos. El catálogo ternario anterior
también admite reparación con un solo modo auxiliar: el offset 13
permite 5+8=0+13 y 13+16=0+29.

### Extensión algebraica

Para una igualdad cualquiera de dos listas de n frecuencias,
se fija una frecuencia de referencia c. A los prefijos de cada lado
se les asigna A_j=sum(a_i, i<=j)−(j−1)c y análogamente B_j.
Cada paso satisface A_(j−1)+a_j=A_j+c. Para j=2..n−1 se usan esos
prefijos como modos auxiliares donde no existan ya, y se cierra con
A_(n−1)+a_n=B_(n−1)+b_n. Al sumar las relaciones, las incidencias de
todos los auxiliares se cancelan. Por tanto, a lo sumo 2(n−2) modos
auxiliares permiten sustituir esa relación por observaciones de orden
dos. No se garantiza que los nuevos modos estén dentro de banda,
que sean accesibles o que la señal combinada sea estable al ruido.
El ejemplo mínimo dentro de banda es más fuerte que esa cota general.

## Reproducción
Python 3 y SymPy; C++17 opcional para reproducir el barrido.

    sha256sum -c SHA256SUMS
    python repair.py
    python ternario.py
    python puentes_ternarios.py
    g++ -O3 -std=c++17 search.cpp -o search && ./search | diff - candidatos.txt

No se modificaron repositorios ni depósitos.
