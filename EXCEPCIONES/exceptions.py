#Manejo de excepciones y Errores
while True:
    try:
        divisor = int(input('Ingrese un numero divisor: '))
        result = 100 / divisor
        print(result)
    except ZeroDivisionError as e:
        print('Error: el divisor no puede ser cero')
        print('Ha ocurrido un error:', e)
    except ValueError as e:
        print('Error: That was no valid number. Try again')
        print('Ha ocurrido un error', e)