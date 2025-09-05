class inmutable_point:
    def __new__(cls, x, y):
        # We validate: We ensure that the coordinates are non-negatives before of create the object
        if x < 0 or y < 0:
            raise ValueError('The coordinates must be non-negative')
        # We call to __new__ from the parent class (object) for create the new instance
        instance = super().__new__(cls)
        return instance
    
    def __init__(self, x, y):
        # Here we simply we initialize the attributes of object that already was created
        self.x = x
        self.y = y
        
    def __repr__(self):
        return f'Inmutable Point({self.x}, {self.y})'

# Use of the class

# Sucessful creation (The coordinates are validate)
p1 = inmutable_point(10, 20)
print(f'Created object: {p1}')

# try of modify a attribute after of the created
try:
    p1.x = 5
except AttributeError as e:
    print('Error the try modify the object: {e}')
    
# Try of the create a object invalid (the validate of __new__ failure)
try:
    p2 = inmutable_point(-5, 2)
except ValueError as e:
    print(f'\nError the try create the object: {e}')