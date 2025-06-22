# Listas por comprensión, creación y optimización de listas
# list comprehensions:[expesión for item in iterable if condition]

# Doble de los numeros
the_double_numbers = [x*2 for x in range(1, 10)]
print(the_double_numbers)

# Filtrar y transformar en un solo paso
words = ['sol', 'mar', 'montaña', 'rio', 'estrella']
print(words)

with_more_three_words = [word.upper() for word in words if len(word)>3]
print(with_more_three_words)

# Crear un diccionario combinando ambas listas con list comprehensions
keys = ['nombre', 'edad', 'ocupacion']
values = ['Juan', 30, 'Inginiero']

both_list = {keys[i]: values[i] for i in range(len(keys))}
print('Diccionario Creado:',both_list)


# Anidación de list comprehensions
matriz = [[1,2,3],
          [4,5,6],
          [7,8,9]]

transposed = [[row[i] for row in matriz] for i in range(len(matriz[0]))]
print('Transpuesta con list comprehensions:',transposed)

# Extraer informacion de una lista de diccionarios con list comprehension
personas= [
    {'name':'Juan', 'edad':25, 'ciudad':'Madrid'},
    {'name':'Ana', 'edad':32, 'ciudad':'Madrid'},
    {'name':'Pedro', 'edad':20, 'ciudad':'Barcelona'},
    {'name':'Laura', 'edad':35, 'ciudad':'Madrid'},
]
# extraer la lista de nombres de personas que viven en Madrid y tiene mas de 30 años
names_madrid = [persona['name'] for persona in personas if persona['ciudad'] == 'Madrid' and persona['edad'] > 30]
print('Nombre de personas de Madrid mayores a 30 años:', names_madrid)

# list comprehensions con un else
numbers = [1,2,3,4,5,6,7,8,9]

transformed = [x * 2 if x % 2 == 0 else x for x in numbers]
print('Numeros transformados:',transformed)