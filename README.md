# Benzene-toluene-flash
## Project Overview

This project implements a **Python-based flash calculation** for a binary benzene-toluene-mixture
it is built to study **Vapour fraction** sensitivity against **Temperature and Pressure** and **composition of mixture** against **feed**
## Problem statement
- For a specified **Temperature(T)**,**Pressure(P)** and **initial  benzene feed(z_B)** determine **vapour fraction** and **phase composition** of a benzene toluene mixture.
- Study the effect of **z_B**,**P** and **T** on **vapour fraction** keeping T within given range for chosen antoine constants
- If the condition gives only a single phase, the calculator specify the sinle phase is either complete liquid or complete vapour
## Thermodynamic Theory

### Antoine
It is used to get **saturation pressure of compounds
$$
\log_{10} P^{sat} = A - \frac{B}{T + C}
$$
Where P_sat is in bar and T in Kelvin(K)
| Component | A | B | C | Valid T range (K) |
|---|---|---|---|---|
| Benzene | 4.72583 | 1660.652 | −1.461 | 333.4 – 373.5 |
| Toluene | 4.07827 | 1343.943 | −53.773 | 308.52 – 384.66 |

### Raoults law
As mixture is considered to be ideal. Raoults law can be used here to get **K** the equiblrium constant as
$$
y_i P = x_i P_i^{sat}(T)
$$

$$
K_i = \frac{y_i}{x_i} = \frac{P_i^{sat}(T)}{P}
$$
here,
x_i is the composition of compound in liquid phase where as as y_i is the compositon of compound in vapour phase
