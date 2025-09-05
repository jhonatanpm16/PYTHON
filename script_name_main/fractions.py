import math

class Fraction():
    def __init__(self, numerator, denominator):
        common = math.gcd(numerator, denominator) 
        self.numerator = numerator // common
        self.denominator = denominator // common
        
    def __str__(self):
        return f'{self.numerator}/{self.denominator}'

    def __repr__(self):
        return f'Fraction({self.numerator}, {self.denominator})'

    def __add__(self, other):
        if isinstance(other, Fraction):
            new_numerator = (self.numerator * other.denominator) + (other.numerator * self.denominator)
            new_denominator = self.denominator * other.denominator
            return Fraction(new_numerator, new_denominator)
        return NotImplemented
    
    def __eq__(self, value):
        if isinstance(value, Fraction):
            return self.numerator == value.numerator and self.denominator == value.denominator
        return NotImplemented
    
f1 = Fraction(2, 4)
f2 = Fraction(6, 12)

suma = f1 + f2
print(f'La suma es: {suma}')
print(f1 == f2)