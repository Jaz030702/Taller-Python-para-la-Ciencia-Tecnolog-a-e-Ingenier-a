# Actividad 2: números pares

numeros = []

for i in range(15):
    n = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(n)

pares = sum(1 for n in numeros if n % 2 == 0)
print("Cantidad de números pares:", pares)

for i in range(len(numeros)):
    if numeros[i] % 2 != 0:
        numeros[i] += 1

print("Lista final de números pares:")
print(numeros)
