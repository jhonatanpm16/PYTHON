# Generador, es una funcion que produce una secuencia de numeros en los cuales podemos iterar usando yield

# Generador de numeros pares
def even_numbers(limit):
    x = 0
    while x <= limit:
        yield x
        x = x + 2

for numbers in even_numbers(20):
    print(numbers)

#Generador de numeros impares
def odd_numbers(limit):
    x = 1
    while x < limit:
        yield x
        x = x + 2

for num in odd_numbers(10):
    print(num)
