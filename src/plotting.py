from flash import flash_calculation
from matplotlib import pyplot as plt
import numpy as np

# P = 0.5
# z = np.array([0.4, 0.6])
# vapour_fraction = []
#
# Temperature = np.linspace(335, 370, 300)
#
# for T in Temperature:
#     result = flash_calculation(T, P, z)
#     beta = result["Vapour fraction"]
#     vapour_fraction.append(beta)
#
# plt.plot(Temperature, vapour_fraction)
# plt.xlabel("Temperature (K)")
# plt.ylabel("Vapour fraction (β)")
# plt.title("Effect of Temperature on Vapour Fraction")
# plt.grid()
# plt.show()
# T = 350
# z = np.array([0.4, 0.6])
# vapour_fraction = []
#
# Pressure = np.linspace(0.2, 1, 300)
#
# for P in Pressure:
#     result = flash_calculation(T, P, z)
#     beta = result["Vapour fraction"]
#     vapour_fraction.append(beta)
#
# plt.plot(Pressure, vapour_fraction)
# plt.xlabel("Temperature (K)")
# plt.ylabel("Vapour fraction (β)")
# plt.title("Effect of Temperature on Vapour Fraction")
# plt.grid()
# plt.show()
T = 350
z = np.array([0.4, 0.6])
vapour_fraction = []

Pressure = 0.5
for P in Pressure:
    result = flash_calculation(T, P, z)
    beta = result["Vapour fraction"]
    vapour_fraction.append(beta)

plt.plot(Pressure, vapour_fraction)
plt.xlabel("Temperature (K)")
plt.ylabel("Vapour fraction (β)")
plt.title("Effect of Temperature on Vapour Fraction")
plt.grid()
plt.show()
