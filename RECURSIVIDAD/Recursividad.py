# Recursibidad Factoriales

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

# imprime de las dos formas
factorial_5 = print(factorial(5))
#print(factorial_5)