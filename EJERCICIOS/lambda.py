# Funciones lambda uso y aplicaciónes practicas

# suma de dos numeros
add = lambda a, b: a + b
print(add(10, 4))

# multiplicación
multiply = lambda a, b: a * b
print(multiply(2, 3))

# Cuadrado de cada numero
numbers = range(11)
squared_numbers = list(map(lambda x: x*2, numbers))
print('Cuadrados:', squared_numbers)

# manera de seleccionar si cumplen una condicion utilizamos a filter.
# Pares.

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print('Pares:', even_numbers)