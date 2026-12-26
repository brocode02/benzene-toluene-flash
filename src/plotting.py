from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from flash import flash_calculation

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def save_plot(filename):
    plt.savefig(RESULTS_DIR / filename, dpi=300, bbox_inches="tight")


# ---------- Sweep 1: change feed composition ----------
T = 350
P = 0.5

zB_list = np.linspace(0, 1, 200)
xB_list = []
yB_list = []
beta_list = []

for zB in zB_list:
    z = [zB, 1 - zB]
    result = flash_calculation(T, P, z)

    beta_list.append(result["Vapour fraction"])

    x = result["liquid composition"]
    y = result["vapour composition"]

    if x is None:
        xB_list.append(np.nan)
    else:
        xB_list.append(x["benzene"])

    if y is None:
        yB_list.append(np.nan)
    else:
        yB_list.append(y["benzene"])

# ---------- Sweep 2: change temperature ----------
P = 0.5
z = [0.4, 0.6]

T_list = np.linspace(335, 370, 300)
beta_vs_T = []

for T in T_list:
    result = flash_calculation(T, P, z)
    beta_vs_T.append(result["Vapour fraction"])

# ---------- Sweep 3: change pressure ----------
T = 350
z = [0.4, 0.6]

P_list = np.linspace(0.2, 1, 300)
beta_vs_P = []

for P in P_list:
    result = flash_calculation(T, P, z)
    beta_vs_P.append(result["Vapour fraction"])

# ---------- Plots ----------
plt.figure()
plt.plot(zB_list, xB_list, color="tab:blue", linewidth=2, label="Liquid, xB")
plt.plot(zB_list, yB_list, color="tab:green", linewidth=2, label="Vapour, yB")
plt.plot(zB_list, zB_list, color="gray", linestyle=":", label="Feed, zB")
plt.xlabel("Feed benzene mole fraction, zB")
plt.ylabel("Benzene mole fraction")
plt.legend()
plt.title("Phase compositions vs feed (T = 350 K, P = 0.5 bar)")
plt.grid(True)
save_plot("compositions_vs_feed.png")

plt.figure()
plt.plot(zB_list, beta_list)
plt.xlabel("Feed benzene mole fraction, zB")
plt.ylabel("Vapour fraction, beta")
plt.title("Vapour fraction vs feed composition (T = 350 K, P = 0.5 bar)")
plt.grid(True)
save_plot("beta_vs_feed.png")

plt.figure()
plt.plot(T_list, beta_vs_T)
plt.xlabel("Temperature (K)")
plt.ylabel("Vapour fraction, beta")
plt.title("Vapour fraction vs temperature (P = 0.5 bar, zB = 0.4)")
plt.grid(True)
save_plot("beta_vs_temperature.png")

plt.figure()
plt.plot(P_list, beta_vs_P)
plt.xlabel("Pressure (bar)")
plt.ylabel("Vapour fraction, beta")
plt.title("Vapour fraction vs pressure (T = 350 K, zB = 0.4)")
plt.grid(True)
save_plot("beta_vs_pressure.png")

plt.show()
