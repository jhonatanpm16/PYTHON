# Calculadora basica
def add(a, b):
    return a + b

def substract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def calculator():
    while True:
        print('Seleccione una operación')
        print('1. Suma')
        print('2. Resta')
        print('3. Multiplicación')
        print('4. División')
        print('5. Salir')
        
        opcion = (input('Ingrese una opción: (1, 2, 3, 4, 5): '))
        
        if opcion == '5':
            print('Saliendo de la calculadora')
            break
            
        if opcion in ['1', '2', '3', '4']:
            num1 = float(input('Ingrese el primer numero:'))
            num2 = float(input('Ingrese el segundo numero:'))
            
            if opcion == '1':
                print('La suma es: ', add(num1, num2))
            elif opcion == '2':
                print('La resta es: ', substract(num1, num2))
            elif opcion == '3':
                print('La multiplicación es: ', multiply(num1, num2))
            elif opcion == '4':
                print('La dividión es: ', divide(num1 / num2))
                
            else:
                print('Opcion no válida, Por favor intenta de nuevo')

calculator()