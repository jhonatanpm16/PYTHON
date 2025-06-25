# Listas por comprensión, creación y optimización de listas
# list comprehensions:[expesión for item in iterable if condition]
squares = [x**2 for x in range(1,11)]
#print('Cuadrados', squares)

# Transformar °C a °F
celcius = [0, 10, 20, 30, 40]
fahrenheit = [(temp * 9/5) * 32 for temp in celcius]
#print('temperatura en °f: ', fahrenheit)

# Numeros pares
evens = [x for x in range(1, 21) if x % 2 == 0]
#print(evens)

# Numeros impares
odds = [x for x in range(1, 21) if x % 2 == 1]
#print(odds)

# Hallar la transpuesta de una matriz, se cambian las filas por las columnas
matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]

transposed = [[row[i] for row in matrix] for i in range(len(matrix[1]))]
print(matrix)
print(transposed)

# Hallar la transpuesta de una matriz en varia lineas

