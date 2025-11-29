import numpy as np

temps = np.array([20, 23, 27, 25, 23, 19])
print('Temperaturas:', temps)
print('Promedio:', temps.mean())
print('Mínimo:', temps.min())
print('Máximo:', temps.max())

voltajes = np.array([5,5,5,5])
corrientes = np.array([1,2,3,5])
potencias = voltajes * corrientes
print('Potencias:', potencias)
