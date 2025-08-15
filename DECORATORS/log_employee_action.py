import datetime

def log_employee_action(func):
    def wrapper(employee_name):
        result = func(employee_name)
        
        action_name = func.__name__
        timestamp = datetime.datetime.now()
        
        log_message = f"[{timestamp}] Empleado '{employee_name} ha realizado la acción '{action_name}.\n'"
        
        with open('employee_actions.log', 'a') as log_file:
            log_file.write(log_message)
            
            return result
    return wrapper

# Uso del decorador en funciones de empleados

@log_employee_action
def clock_in(employee_name):
    print(f'{employee_name} ha registrado su entrada.')
    return True

@log_employee_action
def clock_out(employee_name):
    print(f'{employee_name} ha registrado su salida.')
    return True

@log_employee_action
def take_break(employee_name):
    print(f'{employee_name} ha salido a descasar.')    

if __name__ == '__main__':
    clock_in('Ana')
    clock_out('Maria')
    take_break('San Juan')