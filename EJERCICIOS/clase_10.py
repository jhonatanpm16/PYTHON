# Diccionarios, uso y manipulación de datos
numbers = {1:'uno', 2:'dos', 3:'tres'}
#Si queremos extraer algun datos tenemos que hacer referencia a una llave
print(numbers[2])

information = {'nombre': 'Jhonatan',
                'Apellido': 'Pompeyo Martinez',
                'Altura': 1.70,
                'Edad': 22}
print(information)
del information['Edad']
print(information)

# Utilizar los metodos que son propios de los diccionarios
claves = information.keys()
print(claves)
#print(type(claves))
values = information.items()
print(values)
contacts = {'Jhonatan':{
                'Apellido': 'Pompeyo Martinez',
                'Altura': 1.70,
                'Edad': 22},
                'Diego':{
                'Apellido': 'Pompeyo Marinez',
                'Altura': 1.65,
                'Edad': 20}}
print(contacts['Jhonatan'])
