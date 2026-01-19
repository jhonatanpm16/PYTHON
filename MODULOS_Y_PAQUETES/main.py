import operations

try:
    print(operations.sum(2,'a'))
except TypeError as e:
    print('Error, Enter a validate number ')
    print('An error has ocurred', e)


print(operations.subtract(1, 1))