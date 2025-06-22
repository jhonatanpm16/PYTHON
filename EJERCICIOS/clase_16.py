# Iteración y control de flujo con bucles
numbers = [1, 2, 3, 4, 5, 6]
for i in numbers:
    print('Aqui i es igual a: ', i + 1)

# iterar en una collecion de datos del inicio al final
for i in range(3, 10):
    print(i)
    
# dentro del for tambien se utiliza la condicional if
fruits = ['Manzana', 'Pera', 'Uva', 'Naranja', 'Tomate']
for fruit in fruits:
    print(fruit)
    if fruit == 'Naranja':
        print('Fruta encontrada')
        
# mientras se cumpla la condición vamos a entrar dentro del cuerpo de while
#para buscar un dato en especifico utilizamos la palabra reservada break
x = 0
while x < 5:
    if x == 3:
        break
    print(x)
    x += 1

# cuando no quiero terminar el codigo y lo que quiero es saltar o omitir el paso que estoy queriendo evaluar 
for i in numbers:
    if i == 3:
        continue
    print('Aqui i es igual a: ', i)