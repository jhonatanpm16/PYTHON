class Rectangule:
    def __init__(self, width, height):
        self._width = width
        self.height = height

    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError('The width must be a positive number')
        self._width = value
        
# Use:
r1 = Rectangule(10, 5)
r1.width = 12
print(f'New width: {r1.width}')

try:
    r1.width = -3
except ValueError as e:
    print(e)