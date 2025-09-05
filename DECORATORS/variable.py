# variable positional and variable keyword arguments
def my_function(arg_fixed, *args, **kwargs):
    print(f'Argumento fijo: {arg_fixed}')
    print(f'Argumentos posicionales: {args}')
    print(f'Argumentos |de palabra clave: {kwargs}')

my_function('valor fijo', 1, 2, 3, a=2, b=3)