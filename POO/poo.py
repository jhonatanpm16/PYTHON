# Programación orientada a objetos: clases y metodos basicos
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def greet(self):
        print(f'Hola mi nombre es {self.name} y tengo {self.age}')
        
# voy a crear una variiables pero que es un objeto
person1 = Person('Ana', 30)
person2 = Person('Luis', 25)

#LLamada a los metodos
person1.greet()
person2.greet()