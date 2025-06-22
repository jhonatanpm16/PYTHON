#copiar listas, sin compartir memoria con slicing

#apuntan al mismo espacio en memoria
a = [1,2,3,4,5]
b = a

print(a)
print(b)
del a[0]
print(a)
print(b)
print(id(a))
print(id(b))

#utilizamos el slicing para que no apunte al mismo espacio en memoria
c = a[:]
print(id(a))
print(id(b))
print(id(c))

#Modificacion en a y revisar el resultado en c
a.append(6)
print((a))
print((b))
# En c no se añade
print((c))