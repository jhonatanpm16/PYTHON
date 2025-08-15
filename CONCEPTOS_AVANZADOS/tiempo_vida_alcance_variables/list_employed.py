'''# Variable local (limite del sueldo)
salary_limit = 2100

def list_employed(employees):
    # Variable local (resultado filtrado)
    high_salary_employees = [emp for emp in employees if emp ['salary'] > salary_limit]
    return high_salary_employees

employees_data =  [
        {'name': 'Erika','age': 19,'salary': 2000},
        {'name': 'Luis','age': 21,'salary': 2400},
        {'name': 'Ana', 'age': 22, 'salary': 2500}
    ]

# Uso de la función
result = list_employed(employees_data)
print(result)'''

# Variable global
salary_limit = 2200

def list_employed(employees):
    # variable local (resultado filtrado)
    high_salary_employees= []
    
    for emp in employees:
        if emp['salary'] > salary_limit:
            high_salary_employees.append(emp)
    return high_salary_employees
    
employees_data =  [
        {'name': 'Erika','age': 19,'salary': 2000},
        {'name': 'Luis','age': 21,'salary': 2400},
        {'name': 'Ana', 'age': 22, 'salary': 2500}
    ]

#Variable global
result = list_employed(employees_data)
print("Empleados con salario mayor a", salary_limit, ":")
print(result)