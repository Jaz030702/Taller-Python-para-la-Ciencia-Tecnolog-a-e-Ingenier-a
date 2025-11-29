import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv('../../Users/Jazmi/Downloads/datos.csv')


# Gráfica de alumno
alumno = 3
notas = df[df['ID'] == alumno][['Parcial 1','Parcial 2','Parcial 3']].iloc[0]

plt.plot(['Parcial 1','Parcial 2','Parcial 3'], notas)
plt.ylim(0,10)
plt.ylabel("Calificaciones")
plt.title(f"Evaluación Alumno {alumno}")
plt.show()

# Gráfica de temperatura
tiempo = [1,4,6,8,10,12]
temps = [20,23,27,25,23,19]

plt.plot(tiempo, temps)
plt.xlabel("Tiempo (hrs)")
plt.ylabel("Temperatura (°C)")
plt.grid(True)
plt.show()

# Gráfica de barras
mat = ['Programacion','Fisica','Geometria','Calculo']
prom = [67,45,78,92]

plt.bar(mat, prom)
plt.xlabel("Materias")
plt.ylabel("Promedio")
plt.show()

# Histograma
calfs = np.array([60,70,45,67,89,34,23,4,56,65,98])
plt.hist(calfs, bins=5)
plt.show()
