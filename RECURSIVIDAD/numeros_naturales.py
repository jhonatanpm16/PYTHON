# Recursividad calcular la sumatoria de numeros naturales

def natural_numbers(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return n + natural_numbers(n-1)

numbers = (natural_numbers(4))
print(numbers)

