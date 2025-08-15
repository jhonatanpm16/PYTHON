'''while True:
    try:
        x = int(input('Please enter a number: '))
        break
    except ValueError:
        print('Oops! That was no valid number. Try again...')
    
'''

'''
class B(Exception):
    pass

class C(B):
    pass

class D(C):
    pass

for cls in [B, C, D]:
    try:
        raise cls()
    except D:
        print('D')
    except C:
        print('C')
    except B:
        print('B')
    
'''

'''try:
    raise Exception('spam', 'eggs')
except Exception as inst:
    print(type(inst))
    print(inst.args)
    print(inst)
    
    x, y = inst.args
    print('x = ', x)
    print('y = ', y)
    '''
    
'''import sys

try:
    f = open('my_file.txt')
    s = f.readline()
    i = int(s.strip())
except OSError as e:
    print(f'An unexpected error occurred while accessing the file. Details: {e}')
except FileNotFoundError as e:
    print(f'Error: The file myfile.txt was not found. Make sure its spelled correctly and that the file is in the correct location. Details: {e} ')
except ValueError as e:
    print(f'Could not convert data to an integer')
except Exception as e:
    print(f'Unexpected error: {e=}, {type(e)=}')'''

    
import sys

for arg in sys.argv[1:]:
    try:
        f = open(arg, 'r')
    except OSError:
        print('canot open', arg)
    else:
        print(arg, 'has', len(f.readlines()), 'lines')
        f.close()