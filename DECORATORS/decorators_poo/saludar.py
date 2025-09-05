def greet(**people):
    for name, message in people.items():
        print(f'Hola {name}, {message}')
        
greet(Ana='bienvenida', Luis='es un placer')