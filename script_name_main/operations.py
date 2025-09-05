def sum(a, b):
    '''Returns the sum of two numbers'''
    return a + b

print('this module of operations.py it is loading...')

if __name__ == '__main__':
    print('---executing the script directly ---')
    result = sum(5, 2)
    print(f'The result of the sum is: {result}')