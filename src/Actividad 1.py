# Actividad 1: imprimir información personal

print('Hola', '', 'Mundo')

Nombre = 'Jazmin'
Carrera = 'ISC'

print(f"{Nombre} Es de la Carrera de {Carrera}")
print(f'{Nombre} Es de la Carrera de {Carrera}')

nombre = 'Jazmin'
edad = 23
carrera = 'Sistemas computacionales'
semestre = '8vo'

print('hola', nombre, 'de', carrera, 'es una estudiante de', edad, 'años, y va en', semestre, 'semestre')
print('hola'+ nombre+ ' de la carrera de '+ carrera)

nombre = input('¿Como te llamas? ')
edad = int(input('Tu edad: '))
estatura = float(input('Tu estatura: '))
print(f'Hola {nombre} de {edad} años y mides: {estatura} cm')
