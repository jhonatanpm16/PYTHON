class Coordenate():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f'Coordinate(x={self.x}, y={self.y})'

    def __str__(self):
        return f'({self.x}, {self.y})'
    
    def __add__(self):
        if isinstance(other, Coordenate):
            return Coordenate(self.x + other.x, self.y + other.y)
        return NotImplemented
    
    def __sub__(self, other):
        if isinstance(other, Coordenate):
            return Coordenate(self.x - other.x, self.y - other.y)
        return NotImplemented
    
    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Coordenada(self.x * scalar, self.y * scalar)
        return NotImplemented
    
    def __len__(self):
        "Devuelve el numero de dimensiones de la coordenada"
        return 2
    
    def __truediv__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Coordenate(self.x / scalar, self.y / scalar)
        return NotImplemented
    
    def __eq__(self, value):
        if isinstance(value, Coordenate):
            return self.x == value.x and self.y == value.y
        return NotImplemented

