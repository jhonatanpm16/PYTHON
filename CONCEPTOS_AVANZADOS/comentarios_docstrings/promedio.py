def calculate_average(numbers):
    '''
    Calcula el promedio de una lista de numeros
    
    Parametros:
    numbers (list) : Una lista de numerois enteros o flotantes
    
    Retorna :
    float:  El promedio  de los numeros en la lista
    
    '''
    return sum(numbers) / len(numbers)

#Imprimiendo el resultado de la funcion
print(calculate_average([1, 4, 3, 2,])) # Imprimiendo el resultado de la funcion