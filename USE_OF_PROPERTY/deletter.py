class Rectangule:
    def __init__(self, width, height):
        self._width = width
        self._height = height
        
    @property
    def width(self):
        return self._width
    
    @width.deleter
    def width(self):
        del self._width
        print('Width deleted')
        
# Use:
rect = Rectangule(10, 5)
del rect.width