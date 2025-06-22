# Iteradores y generadores: uso eficiente de memoria

# Crear una lista
my_list = [1,2,3,4]

# Obtener itearador
my_iter = iter(my_list)

# Usar el iterador, netx nos va ayudar para ir viendo cuales 
# son los valores que se van guardando en memoria 
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
#cundo termino de iterar ya no puedo volver a iterar los elementos
#print(next(my_iter))


