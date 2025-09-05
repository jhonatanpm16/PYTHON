import math

class Circulo():
    def __init__(self, radio):
        self._radio = radio
        
    @property
    def area(self):
        return math.pi * (self._radio ** 2)

c = Circulo(5)
print(c.area)