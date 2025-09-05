class Saludo():
    def __init__(self, message):
        self.message = message
        
    def show(self, name):
        return f'{self.message} {name}'
    
greeting = Saludo('Hi')
print(greeting.show('Jhon'))
print(greeting.show('Maria'))