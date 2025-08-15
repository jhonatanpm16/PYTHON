#Metodos de diccionarios

persona = {'Nombre': 'Ana', 'Edad':23}
print(persona.get('Nombre'))
print(persona.get('Altura'))
print(persona.keys())
print(persona.values())
print(persona.items())
persona.update({'Ciudad': 'Madrid'})
persona.pop('Edad')
print(persona)