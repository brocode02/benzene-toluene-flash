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

Here, $\beta$ is the vapour fraction i.e. V/F, and $z_i$ is the feed mole fraction.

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

The numerical method used here is **Brent's root-finding method**.
- After the phase check, the root is known to lie between 0 and 1 , which Brent can use as its boundary
- Unlike Newton-Raphson it needs no derivative
- It combines the speed of secant method with the reliability of bisection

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

## Installation and Usage

Tested with Python 3.15.

```bash
git clone https://github.com/brocode02/benzene-toluene-flash
cd benzene-toluene-flash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the calculator:

```bash
python src/flash.py
```

## Results

### Vapour Fraction vs Temperature
![Vapour fraction vs temperature](results/beta_vs_temperature.png)

At a constant pressure of 0.5 bar and feed benzene mole fraction of 0.4, the mixture remains entirely liquid below **345.82 K**, which is its bubble-point temperature. Above **352.28 K**, the mixture becomes entirely vapour, reaching its dew-point temperature.

Between these two temperatures, liquid and vapour phases coexist, and the vapour fraction β increases with temperature. This occurs because increasing temperature raises the saturation pressures of the components, which increases their equilibrium ratios (K-values), favouring the vapour phase.

Therefore, according to the ideal Raoult's Law model, the flash drum must operate between approximately **345.82 K and 352.28 K** to maintain two-phase equilibrium under these specified feed and pressure conditions.

### Vapour Fraction vs Pressure
![Vapour fraction vs pressure](results/beta_vs_pressure.png)

At a constant temperature of 350 K and feed benzene mole fraction of 0.4, the mixture remains entirely in the vapour state below **0.4625 bar**, which is its dew-point pressure. Above **0.5745 bar**, the mixture becomes entirely liquid, reaching its bubble-point pressure.

Between these two pressure limits, liquid and vapour phases coexist. The vapour fraction β decreases as pressure increases. This occurs because, at constant temperature, the saturation pressures of the components remain constant, while increasing system pressure decreases their equilibrium ratios (K-values), according to $K_i = P_i^{sat}/P$. This favours the liquid phase and promotes condensation.

Therefore, according to the ideal Raoult's Law model, the flash drum must operate between approximately **0.4625 bar and 0.5745 bar** to maintain two-phase equilibrium under these specified feed and temperature conditions.

### Vapour Fraction vs Feed Composition
![Vapour fraction vs feed composition](results/beta_vs_feed.png)

At a constant temperature of **350 K** and pressure of **0.5 bar**, the mixture remains entirely liquid below a benzene feed mole fraction ($z_B$) of **0.268**. Above **0.491**, the mixture becomes entirely vapour.

Between these two feed compositions, liquid and vapour phases coexist, and the vapour fraction ($\beta$) increases with the benzene content of the feed. Since temperature and pressure remain constant, the K-values and equilibrium liquid and vapour compositions remain constant. Therefore, increasing the benzene feed fraction changes the relative amounts of the two phases rather than their individual compositions. This relationship is described by the lever rule:

$$
\beta = \frac{z_B - x_B}{y_B - x_B}
$$

At the lower boundary ($z_B = x_B$), the feed is a saturated liquid and $\beta = 0$. At the upper boundary ($z_B = y_B$), it is a saturated vapour and $\beta = 1$.

Therefore, according to the ideal Raoult's Law model, the feed benzene mole fraction must lie between approximately **0.268 and 0.491** to maintain two-phase equilibrium under these specified operating conditions.

### Phase Compositions vs Feed Composition
![Phase compositions vs feed composition](results/compositions_vs_feed.png)

At constant temperature (350 K) and pressure (0.5 bar), the equilibrium K-values of benzene and toluene remain constant. For this ideal binary mixture, these fixed K-values determine constant liquid and vapour equilibrium compositions within the two-phase region.

As the benzene feed mole fraction ($z_B$) increases, the equilibrium liquid and vapour compositions remain unchanged at $x_B \approx 0.268$ and $y_B \approx 0.491$. The vapour is therefore richer in benzene, the more volatile component, than the liquid.

Outside the two-phase region, only one phase exists, so its composition equals the feed composition and follows the diagonal line.

## Validation Against DWSIM

To check whether my Python flash calculator was giving reliable results, I compared it with DWSIM using the **Ideal (Raoult's Law)** property package.

Both simulations were run at the same operating conditions:

| Parameter | Value |
|---|---:|
| Temperature | 350 K |
| Pressure | 0.5 bar |
| Feed flow rate | 100 kmol/h |
| Benzene mole fraction | 0.4 |
| Toluene mole fraction | 0.6 |

### Comparison of Results

The results obtained from both simulations are shown below:

| Parameter | Python Model | DWSIM |
|---|---:|---:|
| Vapour fraction ($\beta$) | 0.590931 | 0.548320 |
| Liquid benzene fraction ($x_B$) | 0.268461 | 0.275179 |
| Liquid toluene fraction ($x_T$) | 0.731539 | 0.724821 |
| Vapour benzene fraction ($y_B$) | 0.491057 | 0.502822 |
| Vapour toluene fraction ($y_T$) | 0.508943 | 0.497178 |

There was a noticeable difference in the calculated vapour fractions. Instead of assuming that something was wrong with the Python calculation, I looked into how both programs calculate the saturation pressure of each component.

### Difference in Vapour-Pressure Correlations

My Python implementation uses the three-constant Antoine equation:

$$
\log_{10}P_i^{sat}=A_i-\frac{B_i}{T+C_i}
$$

DWSIM uses a different five-parameter correlation:

$$
P_i^{sat}=\exp\left(A+\frac{B}{T}+C\ln(T)+DT^E\right)
$$

I checked the coefficients listed in DWSIM's pure compound properties and calculated the saturation pressures at 350 K.

| Component | Python (bar) | DWSIM (bar) |
|---|---:|---:|
| Benzene | 0.914579 | 0.913629 |
| Toluene | 0.347857 | 0.342958 |

The difference is relatively small for benzene but more noticeable for toluene. Since saturation pressure is used to calculate the K-values, even this difference affects the final flash calculation. Toluene's saturation pressure differs by only about 1.4%, yet the vapour fraction moves from 0.591 to 0.548, so the result is quite sensitive to vapour-pressure data in this narrow two-phase region.

### Checking the Flash Calculation Again

To find out whether the difference was actually coming from the thermodynamic data, I used the vapour-pressure coefficients displayed in DWSIM in my Python calculation and ran the Rachford-Rice solver again.

The updated results were:

| Parameter | Python with DWSIM coefficients | DWSIM |
|---|---:|---:|
| Vapour fraction | 0.548259 | 0.548320 |
| Liquid benzene fraction | 0.275188 | 0.275179 |
| Vapour benzene fraction | 0.502839 | 0.502822 |

The results are now very close, with only minor differences remaining.

### Conclusion

This comparison helped identify why the initial Python and DWSIM results were different. The main reason was that both programs were using different vapour-pressure correlations.

After using the same coefficients, the Python calculation produced results that were almost identical to DWSIM. This gives confidence that the Rachford-Rice solver and the overall flash calculation are working correctly under the assumptions used in the model.

## Limitations

- The calculator currently supports only benzene–toluene mixtures.
- It assumes ideal liquid and vapour behaviour using Raoult's Law.
- Antoine equations are only valid within their specified temperature ranges.
- The model assumes equilibrium is reached and does not consider the time required for phase separation.
- It performs isothermal flash calculations and does not include an energy balance.
- Validation against DWSIM was performed for a limited set of operating conditions.
