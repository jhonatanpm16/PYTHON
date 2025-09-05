#Manipulación de atributos y objetos

class Persona:
    nombre = 'Ana'
    
p = Persona()
print(getattr(p, 'nombre'))

setattr(p, 'edad', 30)
print(p.edad)

print(hasattr(p, 'nombre'))

