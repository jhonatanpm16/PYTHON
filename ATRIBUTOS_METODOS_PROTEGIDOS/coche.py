class Car():
    def __init__(self, color):
        self._color = color
        
    def get_color_information(self):
        return f'The color of the car is: {self._color}'
    
c1 = Car('red')
print(c1.get_color_information())

