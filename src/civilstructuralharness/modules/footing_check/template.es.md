# Introducción

Este documento verifica la base aislada @@TAG@@ frente a las reacciones de su columna: la tensión en el suelo, el levantamiento, el vuelco y el deslizamiento en cada combinación declarada.

# Datos de diseño

La base es rectangular, de @@B@@ m de largo por @@L@@ m de ancho y @@D@@ m de altura, con @@COVER@@ m de suelo encima. Se adopta un peso específico de @@GC@@ kN/m³ para el hormigón y de @@GS@@ kN/m³ para el suelo, una tensión admisible de @@Q_ADM@@ kPa y un coeficiente de rozamiento base-suelo de @@MU@@ (@@SOIL_SOURCE@@). Se exige un factor de seguridad de @@FS_O@@ al vuelco y de @@FS_S@@ al deslizamiento (@@SAFETY_SOURCE@@).

Los estados de carga en la cabeza de la base son:

@@CASES@@

Las combinaciones son @@COMBINATIONS@@ (@@COMBINATIONS_SOURCE@@).

# Metodología general de cálculo

En cada combinación se suman los estados de carga con sus factores y el peso de la base y del suelo que la cubre. Las fuerzas horizontales actúan en la cabeza, por lo que en el plano de apoyo los momentos son:

$$M_{x,b} = M_x + H_y\,D \qquad M_{y,b} = M_y + H_x\,D \qquad e_x = \frac{M_{y,b}}{N} \qquad e_y = \frac{M_{x,b}}{N}$$

Con la resultante dentro del núcleo central ($|e_x|/B + |e_y|/L \leq 1/6$) toda la base apoya y la tensión máxima es:

$$q_{max} = \frac{N}{B\,L}\left(1 + \frac{6\,|e_x|}{B} + \frac{6\,|e_y|}{L}\right)$$

Con una sola excentricidad fuera del núcleo apoya una parte de la base:

$$q_{max} = \frac{2\,N}{3\,L\,(B/2 - e)}$$

Los factores de seguridad al vuelco y al deslizamiento son:

$$FS_v = \frac{N\,B/2}{M_b} \qquad FS_d = \frac{\mu\,N}{\sqrt{H_x^2 + H_y^2}}$$

Donde:

- $N$: carga vertical total, la de la columna más el peso de la base y del suelo sobre ella, en kN.
- $B$, $L$, $D$: largo, ancho y altura de la base, en m.
- $M_x$, $M_y$, $H_x$, $H_y$: momentos y fuerzas horizontales en la cabeza de la base.
- $\mu$: coeficiente de rozamiento entre la base y el suelo.

Cada combinación declara qué verifica: la tensión en el suelo (servicio), la estabilidad, o ambas.

# Desarrollo del cálculo

@@TABLE@@

# Resultados

@@PASSED@@ de @@TOTAL@@ combinaciones verifican.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Distribución lineal de presiones bajo una base rígida y núcleo central de la sección rectangular.
- Combinaciones, tensión admisible, rozamiento y factores de seguridad declarados por el proyecto, con su fuente.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son la geometría de la base, los pesos específicos, la tensión admisible y el rozamiento del suelo, los factores de seguridad, los estados de carga en la cabeza de la base y las combinaciones con sus factores.
