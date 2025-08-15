import random

# Generar un numero entero aleatorio
random_number = random.randint(1, 10)
print(random_number)


# Elejir colores aleatorios
colors = ['Rojo', 'Azul', 'Verde', 'Gris', 'Amarillo']
random_color = random.choice(colors)
print(random_color)


#Barajar una lista de cartas
cards = ['As', 'Rey', 'Reina', 'Jota', '10']
random.shuffle(cards)
print(cards)