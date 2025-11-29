# if / for / while

x = int(input('Primer valor: '))
y = int(input('Segundo valor: '))

print('¿Qué operación desea?')
print('1) Suma')
print('2) Resta')
print('3) Multiplicación')
print('4) División')

op = int(input())

if op == 1:
    print(x + y)
elif op == 2:
    print(x - y)
elif op == 3:
    print(x * y)
else:
    print(x / y)

for i in range(10):
    print(i)

for i in range(1, 11, 3):
    print(i)

cont = 0
while cont < 5:
    print(f'El valor es: {cont}')
    cont += 1
