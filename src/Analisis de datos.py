import pandas as pd

df = pd.read_csv('../../Users/Jazmi/Downloads/datos.csv')
df.head()


print(df.head())
print(df.describe())

print(f"Promedio parcial 1: {df['Parcial 1'].mean()}")
print(f"Minimo parcial 1: {df['Parcial 1'].min()}")
print(f"Maximo parcial 1: {df['Parcial 1'].max()}")

import numpy as np

df['Prom'] = df[['Parcial 1', 'Parcial 2', 'Parcial 3']].mean(axis=1)
df['Estatus'] = np.where(df['Prom'] >= 7.5, 'Aprobado', 'Reprobado')

print(df)
