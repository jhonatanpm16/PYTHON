# Decorador para validar que los argumentos no esten vacios
def validate_inputs(func):
    def wrapper(username, password):
        if not username or not password:
            print('Error of validation, Username and password are required')
            return False
        # Si la validación es correcta, llamar a la función original
        return func(username, password)
    return wrapper

# Decorator para registrar el intento de inicio de sesión
def log_attept(func):
    def wrapper(username, password):
        # Ejecuta la función original y guarda el resultado
        result = func(username, password)
        
        with open('login_log.txt', 'a') as log_file:
            if result:
                log_file.write(f'[{username}] - Inicio de sesión exitoso.\n')
            else:
                log_file.write(f'[{username}] - Inicio de sesión fallido.\n')
        
        return result
    return wrapper

@log_attept
@validate_inputs
def login(username, password):
    #Lógica de inicio de sesión
    if username == 'admin' and password == 'password123':
        print(f'!Bienvenido, {username}')
        return True
    else:
        print('Nombre de ususario o contraseña incorrectos')
        return False
    
#Pruebas
if __name__ == '__main__':
    print('---Prueba 1: Inicio de sesión exitoso---')
    login('admin', 'password123')
    
    print('\n--- Prueba 2: Inicio de sesión fallido---')
    login('user', '123')
    
    print('\n--- Prueba 3: Validación fallida (username vacio)---')
    login('', 'password123')
    