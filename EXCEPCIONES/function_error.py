#Manejo de excepciones y Errores dentro de una funcion que es llamada
def this_fails():
    x = 1/0

try:
    this_fails()
except ZeroDivisionError as e:
    print('Hanling run-time error: ', e)
    