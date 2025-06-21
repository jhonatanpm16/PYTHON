#Manipulacion de listas, creacion indexacion y metodos basicos

to_do = ['Dirigirnos al hotel',
        'Ir a almorzar',
        'Visitar un museo',
        'Volver al hotel']
print(to_do)

numbers = [1, 2, 3, 4, 'cinco']
print(type(numbers))

mix = ['uno', 2, 3.14, True, [1, 2, 3]]
print(mix)
print(len(mix))
print('Primer elemento', mix[0])
print('Segundo elemento', mix[1])
print('Ultimo elemento', mix[-1])

#slicing o por porciones
string = 'Hola mundo'
print('Primer elemento', string[0])
print('Segundo elemento', string[1])
print('Ultimo elemento', string[-1])
print(mix[0:2])
print(mix[:2])
print(mix[2:])
print(mix[2:-2])

#metodos
print(mix)
#Con append se añade al final
mix.append(False)
print(mix)
mix.append(['a', 'b'])
print(mix)
# Con insert le indicas la posición seguido de la información
mix.insert(1, ['a', 'b'])
print(mix)
mix.insert(4,[28])
print(mix)
mix.insert(0, 10)
print(mix)

print(mix.index(['a', 'b']))
numbers = [1, 2, 100, 90.45, 3, 4, 67]
print(numbers)
print('Mayor', max(numbers))
print('Menor ', min(numbers))

#eliminar una pocición de la lista
del numbers[-1]
print(numbers)
del numbers[:2]
print(numbers)

#ejecuta un error por que ya no existe la lista
del numbers
print(numbers)