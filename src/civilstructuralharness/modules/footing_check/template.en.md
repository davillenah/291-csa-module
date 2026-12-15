# Introduction

This document checks the isolated footing @@TAG@@ against the reactions of its column: the soil pressure, uplift, overturning and sliding under each declared combination.

# Design data

The footing is rectangular, @@B@@ m long, @@L@@ m wide and @@D@@ m deep, with @@COVER@@ m of soil over it. A unit weight of @@GC@@ kN/m³ for the concrete and @@GS@@ kN/m³ for the soil, an allowable pressure of @@Q_ADM@@ kPa and a base-soil friction coefficient of @@MU@@ are adopted (@@SOIL_SOURCE@@). A safety factor of @@FS_O@@ against overturning and of @@FS_S@@ against sliding is required (@@SAFETY_SOURCE@@).

The load cases at the top of the footing are:

@@CASES@@

The combinations are @@COMBINATIONS@@ (@@COMBINATIONS_SOURCE@@).

# General calculation methodology

In each combination the load cases are added with their factors, together with the weight of the footing and of the soil that covers it. The horizontal forces act at the top, so at the bearing plane the moments are:

$$M_{x,b} = M_x + H_y\,D \qquad M_{y,b} = M_y + H_x\,D \qquad e_x = \frac{M_{y,b}}{N} \qquad e_y = \frac{M_{x,b}}{N}$$

With the resultant inside the kern ($|e_x|/B + |e_y|/L \leq 1/6$) the whole base bears and the maximum pressure is:

$$q_{max} = \frac{N}{B\,L}\left(1 + \frac{6\,|e_x|}{B} + \frac{6\,|e_y|}{L}\right)$$

With one eccentricity outside the kern part of the base bears:

$$q_{max} = \frac{2\,N}{3\,L\,(B/2 - e)}$$

The safety factors against overturning and sliding are:

$$FS_o = \frac{N\,B/2}{M_b} \qquad FS_s = \frac{\mu\,N}{\sqrt{H_x^2 + H_y^2}}$$

Where:

- $N$: total vertical load, that of the column plus the weight of the footing and of the soil over it, in kN.
- $B$, $L$, $D$: length, width and depth of the footing, in m.
- $M_x$, $M_y$, $H_x$, $H_y$: moments and horizontal forces at the top of the footing.
- $\mu$: friction coefficient between footing and soil.

Each combination declares what it checks: the soil pressure (service), the stability, or both.

# Calculation

@@TABLE@@

# Results

@@PASSED@@ of @@TOTAL@@ combinations meet.

# Conclusions

@@OPEN_MATTERS@@

# References

- Linear pressure distribution under a rigid footing and kern of the rectangular section.
- Combinations, allowable pressure, friction and safety factors declared by the project, with their source.

# Annexes

## Annex A - Input data

The inputs are the geometry of the footing, the unit weights, the allowable pressure and friction of the soil, the safety factors, the load cases at the top of the footing and the combinations with their factors.
