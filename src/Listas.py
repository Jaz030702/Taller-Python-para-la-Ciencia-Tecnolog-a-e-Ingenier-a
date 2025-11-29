# Listas y promedio

calif = [65, 90, 78, 92, 88, 76, 95, 81, 89, 70]

suma = 0
for i in calif:
    suma += i
print(f'Promedio: {suma/len(calif)}')

cantidad = int(input('Cantidad de datos: '))
lista = []

for i in range(cantidad):
    lista.append(int(input('value: ')))

for e in lista:
    print(e)
