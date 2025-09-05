try:
    resultado = 10 / 0
except ZeroDivisionError:
    print('Error: division por cero')
finally:
    print('Esto siempre se executa')
    
# Lanzar excepcion
def valida_edad(edad):
    if edad < 0:
        raise ValueError('La edad no puede ser negativo')
    print('Edad valida')
    
try:
    valida_edad(-9)
except ValueError as e:
    print(f'Se produjo un error {e}')