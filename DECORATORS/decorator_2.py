def check_access(func):
    def wrapper(employee):
        # check if the employee has an 'admin' rol
        if employee.get('role') == 'admin':
            return func(employee)
        else:
            print('ACCESO DENEGADO. Solo los administradores pueden acceder.')
    return wrapper

@check_access
def delete_employee(employee):
    print(f'Empleado {employee['name']} ha sido eliminado')
    
admin = {'name': 'Carlos', 'role': 'admin'}
employee = {'name': 'Ana', 'role': 'employee'}

#delete_employee(admin)
delete_employee(employee)