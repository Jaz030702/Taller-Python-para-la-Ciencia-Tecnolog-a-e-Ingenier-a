
print('Hola','','Mundo')

Nombre = 'Jazmin'
Carrera = 'ISC'

print(f"{Nombre} Es de la Carrera de {Carrera}")
print(f'{Nombre} Es de la Carrera de {Carrera}')

"""**Actividad 1. Imprir nombres, apellido y carrera al que pertenecen**"""

nombre = 'Jazmin'
edad = 23
carrera= 'Sistemas computacionales'
semestre = '8vo'

print('hola', nombre,'de', carrera, 'es una estudiante de', edad, 'años, y va en', semestre,'semestre')
print('hola', nombre,'de', carrera, 'es una estudiante de', edad, 'años, y va en', semestre,'semestre')
print('hola'+ nombre+ ' de la carrera de '+ carrera)

nombre = input('¿Como te llamas?')
edad = int(input('tu edad: '))
estatura = float (input('tu estatura: '))
print(f'Hola {nombre} de {edad} años y mides: {estatura} cm')

"""Operaciones"""

x = 9
y = 15
print(f'lLa suma de los nuemero es :{x+y}')
print(f'lLa resta de los nuemero es :{x-y}')
print(f'lLa  multiplicacion de los nuemero es :{x*y}')
print(f'lLa division de los nuemero es :{int (x+y)}')

"""if/ for/ while"""

x = int(input ('Primer valor: '))
y = int(input ('Segundo valor: '))

print(f'¿Que Operacion desea: ')
print(f'1) Suma')
print(f'2) Resta')
print(f'3) Multiplicacion')
print(f'4) Division')

operacion = int(input())

if operacion == 1:
 print(f'La respuesta es: {x+y}')
elif operacion == 2:
 print(f'La respuesta es: {x-y}')
elif operacion == 3:
 print(f'La respuesta es: {x*y}')
else:
 print(f'La respuesta es: {x/y}')

for i in range(10):
    print(i)

for i in range(1,11,3):
    print(i)

cont = 0

while cont < 5:
   print(f'El valor es:{cont}')
   cont= cont + 1

"""Listas"""

calif = [65, 90, 78, 92, 88, 76, 95, 81, 89, 70]

suma = 0
for i in range(len(calif)):
    #print(f"Calificación {i + 1}: {calif[i]}")
    suma = suma + calif[i]

prom = suma / len(calif)
#print(prom)

op= 0
for e in calif:
    op += e

print (f'promedio:{op/len(calif)}')

cantidad = int(input ('cantidad de datos:'))
lista= []

for i in range(cantidad):
  lista.append(int(input('value:')))

for e in lista:
  print(e)

"""Actividad 2. Dad uan secuencia de 15 numeros , imrpimri cantidad de numero pares, convertir los numeros pares, covertir los numeros impares en pares, e imprimir la lista completa"""

numeros = []
for i in range(15):
    n = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(n)

cantidad_pares = 0
for n in numeros:
    if n % 2 == 0:
        cantidad_pares += 1

print("Cantidad de números pares:", cantidad_pares)

for i in range(len(numeros)):
    if numeros[i] % 2 != 0:
        numeros[i] += 1

print("Lista final de números pares:")
print(numeros)

"""Archivos"""

import pandas as pd

df = pd.read_csv('../../Users/Jazmi/Downloads/datos.csv')
df.head()

df.describe()

print(f'Promedio parcial 1: {df['Parcial 1'].mean()}')
print(f'Minimo parcial 1: {df['Parcial 1'].min()}')
print(f'Maximo parcial 1: {df['Parcial 1'].max()}')

import numpy as np
df['Prom'] = df[['Parcial 1', 'Parcial 2', 'Parcial 3']].mean(axis = 1)
df['Estatus'] = np.where(df['Prom'] >= 7.5, 'Aprobado', 'Reprobado')
df

import matplotlib.pyplot as plt

alumno = 3
notas = df[df['ID'] == alumno][['Parcial 1', 'Parcial 2', 'Parcial 3']].iloc[0]
plt.plot(['Parcial 1', 'Parcial 2', 'Parcial 3'], notas)
plt.ylim(0,10)
plt.ylabel('Calificaciones')
plt.title(f'Evaluacon Alumno {alumno}')
plt.show()

import matplotlib.pyplot as plt

tiempo = [1, 4, 6, 8, 10, 12]
temps = [20, 23, 27, 25, 23, 19]

plt.plot(tiempo, temps)
plt.xlabel('Tiempo (hrs)')
plt.ylabel('Temperatura (C)')
plt.grid(True)
plt.show()

mat = ['Programacion', 'Fisica', 'Geometria', 'Calculo']
prom = [67, 45, 78, 92]

plt.bar(mat, prom)
plt.xlabel('Materias')
plt.ylabel('Promedio')
plt.show()

import numpy as np

temps = np.array([20, 23, 27, 25, 23, 19])
print('Temperaturas:',temps)
print('Promedio:',temps.mean())
print('Minimo:',temps.min())
print('Maximo:',temps.max())

voltajes = np.array([5,5,5,5])
corrientes = np.array([1,2,3,5])
potencias = voltajes * corrientes
print('Potencias:',potencias)

calfs = np.array([60, 70, 45, 67, 89, 34, 23, 4, 56, 65, 98])
plt.hist(calfs, bins = 5)
plt.show()