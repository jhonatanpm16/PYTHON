#Metodos de listas

frutas = ['manzana', 'platano', 'sandia', 'limon']
frutas.append('pera')
frutas.extend(['naranja', 'uva'])
frutas.insert(1, 'kiwi')
frutas.remove('platano')
ultima = frutas.pop()
indice = frutas.index('pera')
frutas.sort()
frutas.reverse()

print(frutas)
print(ultima)
print(indice)