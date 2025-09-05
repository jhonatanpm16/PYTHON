class Person():
    def __init__(self, name, age):
        print('Executing __init__')
        self.name = name
        self.age = age
        
p1 = Person('Gabriel', 'Gomez')
print(f'{p1.name}')
print(f'{p1.name}')
print(p1.age)
print(f'name: {p1.name}, age: {p1.age}')