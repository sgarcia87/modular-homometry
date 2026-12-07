# Selector de sondas a igual confianza: energía gaussiana conjunta

7 diciembre 2026. Investigación dirigida por Sergi Garcia Mecinas, asistida por herramientas de IA. Prototipo separado del selector acotado y de IAMath. No se ha modificado GitHub ni Zenodo.

## Fuente y alcance

El archivo original del paquete reproducible conserva el ZIP recibido: tres hashes verificados, 1.200 controles reproducidos y coincidencia del JSON (tras serializar tuplas como listas). Contiene el modelo de errores complejos acotados, no el código ni los datos de las 420.000 simulaciones gaussianas mencionadas en el mensaje posterior. La extensión de discos gaussianos se reconstruyó usando cobertura conjunta independiente 0,99; reproduce los presupuestos de la comparación anterior.

Este trabajo supone medias complejas con fase y amplitud constantes durante cada lectura, errores gaussianos isotrópicos independientes por componente, por rama y por repetición, desviación típica conocida, amplitudes positivas conocidas, fases nominales conocidas y deriva diferencial determinista acotada D entre ambas lecturas. Una repetición cuesta lo mismo en todas las rutas. No incluye tiempo de montaje, calibración, deriva durante las repeticiones, ruido correlacionado, estimación de parámetros o costes distintos. La confianza es condicional al modelo; no es una garantía experimental.

## Demostración

Sea h la mitad de la distancia circular mínima entre hipótesis (0<h<=pi/2). Para el puente, H=h-D. Si H<=0, este criterio no certifica el puente a ningún presupuesto. Si H>0, la suma de los errores angulares absolutos menor que H garantiza clasificación correcta para cualquier deriva admisible. Sea w_i=N_i (A_i/sigma_i)^2 y Z_i el error complejo normalizado de la media. Sus cuatro coordenadas reales son normales estándar independientes.

La distancia euclídea mínima desde una señal real positiva hasta un rayo que forma un ángulo theta en [0,pi/2] es A sin(theta); para ángulos mayores que pi/2 el ínfimo es A. Por tanto, si la suma de los errores angulares absolutos alcanza H, la energía total ||Z_1||²+||Z_2||² es al menos

E = min_{0<=theta<=H} {w_1 sin²(theta)+w_2 sin²(H-theta)}.

Justificación de la reducción: si la suma de los ángulos absolutos es >=H, se pueden disminuir (sin cambiar sus signos, y limitándolos a H) hasta sumar H. La distancia mínima no aumenta. También cubre errores individuales mayores que pi/2. Se excluye la señal observada exactamente cero, evento de probabilidad cero.

Al escribir sin²(theta)=(1-cos(2theta))/2, el máximo de la combinación de cosenos se alcanza dentro del arco [0,2H], de longitud <=pi. Para H=pi/2 y pesos iguales la expresión es constante. Así,

E = (S - sqrt(S² - 4 w_1 w_2 sin² H))/2, S=w_1+w_2.

El error de clasificación está contenido en el evento energía >=E, cuya probabilidad es <=exp(-E/2)(1+E/2), cola chi-cuadrado de cuatro grados de libertad. El umbral conservador Q4=13,277 garantiza riesgo <0,01. Para ramas iguales y reparto continuo equilibrado E=N(A_B/sigma)^2 sin²(H/2). Con los discos independientes usados para reconstruir la comparación gaussiana anterior se requiere 2*(-2 ln(1-sqrt(0,99)))=21,18323 en lugar de Q4. Reducción aproximada del 37,3 %.

La condición E>=Q4 es equivalente a S>=2Q4 y w_1 w_2 sin²H>=Q4(S-Q4). Usamos una cota racional inferior de sin²H y el umbral racional conservador; por tanto la condición comprobada implica la matemática. Para N fijo, la segunda desigualdad tiene un margen cuadrático cóncavo en N_1. Su vértice, restringido al intervalo entero que satisface la primera desigualdad, da el mejor reparto. Basta comparar los dos enteros vecinos. La factibilidad es monótona en N porque aumentar cualquiera de los pesos no reduce E. Búsqueda binaria del primer presupuesto viable. Es óptimo para este criterio suficiente, no para el verdadero riesgo gaussiano ni para estrategias mixtas/adaptativas.

## Control más exigente para la directa

En la directa el criterio radial usa chi²2 (umbral racional Q2=9,211). Podemos ser menos conservadores: cruzar el borde de un sector de semianchura h implica cruzar al menos uno de dos semiplanos, de distancia normalizada sqrt(w) sin h. Cada proyección del ruido es normal estándar. Por unión de eventos la probabilidad de error es <=2 Phi(-sqrt(w) sin h); para h=pi/2 los semiplanos coinciden y solo hay una cola.

Usamos z=2,58 para dos colas y z=2,33 para una cola. Se prueban las cotas con el cociente de Mills g(z)=(z²+2)/(z³+3z): g'-zg+1=-6/[z²(z²+3)²]<0, de donde integral_{z}^infty exp(-u²/2)du <=g(z) exp(-z²/2) integrando la derivada de g(u)exp(-u²/2). Así ambas cotas dan riesgo <0,01. Se verifica la desigualdad numérica con sumas racionales inferiores de exp y una cota racional inferior de sqrt(2pi). Sin dependencia de funciones estadísticas de coma flotante para aceptar presupuestos.

La cota de pi usa la identidad de Machin pi=16 atan(1/5)-4 atan(1/239), mediante series alternadas. En [0,pi/2], sin es creciente; evaluamos la serie alternada en el extremo inferior y acotamos sin² desde abajo. Los umbrales gaussianos se comprueban con sumas parciales positivas de exp. Las decisiones del prototipo usan Fraction. No hay formalización Lean; la prueba escrita debe revisarse matemáticamente.

## Comparación (r=0,65, sigma=1)

Las columnas de la comparación gaussiana inicial se reconstruyen matemáticamente, no se afirma haber repetido sus 420.000 simulaciones. `directa proyección` y `puente conjunto` son presupuestos conservadores suficientes diferentes; gana el menor de los dos, no necesariamente la ruta de mínimo riesgo verdadero. 

| m | t | deriva | Directa radial inicial | Puente discos | Directa proyección | Puente conjunto | Elección nueva |
|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 0.65 | 0° | 1620 | 1330 | 955 | 834 | puente |
| 2 | 0.65 | 5° | 1620 | 1457 | 955 | 913 | puente |
| 2 | 0.75 | 0° | 1620 | 999 | 955 | 626 | puente |
| 2 | 0.75 | 5° | 1620 | 1095 | 955 | 686 | puente |
| 2 | 0.90 | 0° | 1620 | 694 | 955 | 436 | puente |
| 2 | 0.90 | 5° | 1620 | 760 | 955 | 477 | puente |
| 3 | 0.65 | 0° | 2160 | 2660 | 1561 | 1667 | directa |
| 3 | 0.65 | 5° | 2160 | 3118 | 1561 | 1955 | directa |
| 3 | 0.75 | 0° | 2160 | 1998 | 1561 | 1252 | puente |
| 3 | 0.75 | 5° | 2160 | 2342 | 1561 | 1468 | puente |
| 3 | 0.90 | 0° | 2160 | 1388 | 1561 | 870 | puente |
| 3 | 0.90 | 5° | 2160 | 1627 | 1561 | 1020 | puente |
| 4 | 0.65 | 0° | 3239 | 4540 | 2341 | 2846 | directa |
| 4 | 0.65 | 5° | 3239 | 5684 | 2341 | 3562 | directa |
| 4 | 0.75 | 0° | 3239 | 3410 | 2341 | 2138 | puente |
| 4 | 0.75 | 5° | 3239 | 4269 | 2341 | 2676 | directa |
| 4 | 0.90 | 0° | 3239 | 2368 | 2341 | 1485 | puente |
| 4 | 0.90 | 5° | 3239 | 2965 | 2341 | 1858 | puente |

## Validación

- 1.200 controles originales reproducidos.
- 1.200 repartos enteros aleatorios contrastados con enumeración exhaustiva.
- 600 distancias geométricas contrastadas con minimización escalar y extremos; máximo error relativo numérico en resultados.
- 200 presupuestos contrastados con enumeración de todos los costes y repartos.
- Controles de abstención, datos no exactos, comparación de rutas y mutación de elección.
- 1.620.000 realizaciones Monte Carlo nuevas: 18 escenarios, 30.000 realizaciones para la directa y 30.000 para cada uno de los dos signos de deriva del puente. Los errores observados se guardan por separado. Estas simulaciones comprueban la implementación, no certifican la cobertura universal. No se usa un umbral de éxito empírico para ajustar presupuestos. Los presupuestos de puente resultan muy conservadores frente a la probabilidad observada: cabe estudiar una convolución de fases con cotas numéricas certificadas en una fase posterior.

## Reproducción

Python 3, Fraction (biblioteca estándar). Para los controles numéricos: NumPy y SciPy. 
```
sha256sum -c SHA256SUMS
python selector_conjunto.py
python test_selector.py > resultados_repetidos.json
```
Los valores numéricos del minimizador y de la simulación pueden depender de las versiones. El selector matemático no depende de NumPy o SciPy. No se ha integrado esta rama estadística en el optimizador global de sondas existente; se propone como criterio adicional de generación de opciones a coste fijo. Para combinar rutas, la garantía global debe cubrir conjuntamente todas las lecturas relevantes y la política adaptativa: no basta con asignar 99% a cada subruta. Las cotas del modelo acotado se mantienen como ruta separada. No se ha modificado el código congelado ni los repositorios.
