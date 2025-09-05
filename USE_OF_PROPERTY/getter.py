class Rectangule:
    def __init__(self, width, height):
        self._width = width
        self._height = height
        
    @property
    def area(self):
        '''Calculate the area of the rectangule'''
        return self._width * self._height
    
# Use:
r = Rectangule(8, 5)
print(f'Area of the rectangule: {r.area}')