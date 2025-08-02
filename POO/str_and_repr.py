class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f'{self.name}, {self.age} years old'
    
    def __repr__(self):
        return f'Person(name={self.name}, age={self.age})'


# Create instances of person
person1 = Person('alice', 30)
person2 = Person('Andrew', 26)

# Use of __str__ method
print(person1) # Output: alice, 30 years old

# Use of __repr__ method
print(repr(person2)) # Output: Person(name=Andrew, age=26)    