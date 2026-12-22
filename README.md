# Benzene–Toluene Flash

## Project Overview

This project implements a **Python-based flash calculation** for a binary benzene–toluene mixture. It is built to study the sensitivity of **vapour fraction** to **temperature, pressure and feed composition**, and of **phase compositions** to **feed composition**.

## Problem Statement

- For a specified **temperature (T)**, **pressure (P)** and **feed benzene mole fraction (z_B)**, determine the **vapour fraction** and **phase compositions** of a benzene–toluene mixture.
- Study the effect of **z_B**, **P** and **T** on **vapour fraction**, keeping T within the valid range of the chosen Antoine constants.
- If the conditions give only a single phase, the calculator reports whether it is all liquid or all vapour.

## Thermodynamic Theory

### Antoine Equation

It is used to get the **saturation pressure** of each component:

$$
\log_{10} P_i^{sat} = A_i - \frac{B_i}{T + C_i}
$$

where $P_i^{sat}$ is in bar and $T$ is in kelvin (K).

| Component | A | B | C | Valid T range (K) |
|---|---|---|---|---|
| Benzene | 4.72583 | 1660.652 | −1.461 | 333.4 – 373.5 |
| Toluene | 4.07827 | 1343.943 | −53.773 | 308.52 – 384.66 |

### Raoult's Law

As the mixture is assumed to be ideal, Raoult's law can be used to get the **K-value** (vapour–liquid equilibrium ratio) of each component:

$$
y_i P = x_i P_i^{sat}(T)
$$

$$
K_i = \frac{y_i}{x_i} = \frac{P_i^{sat}(T)}{P}
$$

where $x_i$ is the mole fraction of component $i$ in the liquid phase, $y_i$ is its mole fraction in the vapour phase, $P$ is the system pressure in bar and $P_i^{sat}$ is its saturation pressure in bar.
### Rachford–Rice Equation

Here, β is the vapour fraction i.e (V/F) and z_i is the feed mole fraction

Component mole balance, per mole of feed:

$$
z_i = \beta y_i + (1 - \beta) x_i
$$

Substituting $y_i = K_i x_i$:

$$
x_i = \frac{z_i}{1 + \beta (K_i - 1)}
$$

$$
y_i = K_i x_i
$$

Applying $\sum y_i - \sum x_i = 0$ gives:

$$
f(\beta) = \sum_{i=1}^{2} \frac{z_i (K_i - 1)}{1 + \beta (K_i - 1)} = 0
$$

Single-phase checks:

$$
f(0) \le 0 \quad \Rightarrow \quad \text{all liquid} \ (\beta = 0)
$$

$$
f(1) \ge 0 \quad \Rightarrow \quad \text{all vapour} \ (\beta = 1)
$$

## Numerical Method

The Numerical method used here is **Brent root finding method**
- After the phase check, the root is known to lie between 0 and 1 , which brent can use as its boundary
- Unlike Newton-Raphson it needs no derivative
- It combines the speed of secant method with the realiability of bisection

$$
f(\beta) = \sum_{i=1}^{2} \frac{z_i (K_i - 1)}{1 + \beta (K_i - 1)} = 0, \qquad 0 < \beta < 1
$$

Bracketing condition for a two-phase mixture:

$$
f(0) > 0, \qquad f(1) < 0
$$

Analytical solution for a binary mixture, useful as a check:

$$
\beta = -\frac{z_1 (K_1 - 1) + z_2 (K_2 - 1)}{(K_1 - 1)(K_2 - 1)}
$$

## Model Assumptions

1. The feed is a binary mixture of benzene and toluene.
2. The liquid and vapour phases are ideal, so Raoult's law applies.
3. The outlet liquid and vapour are in equilibrium.
4. Temperature and pressure are uniform throughout the flash vessel.
5. No chemical reaction occurs.
6. The Antoine constants are used only within their common valid range, 333.4–373.5 K.

## Installation## Installation and Usage

Requires Python <version> or newer.

```bash
git clone https://github.com/brocode02/benzene-toluene-flash
cd benzene-toluene-flash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the calculator:

```bash
python flash.py
```

Run the tests:

```bash
pytest
```
