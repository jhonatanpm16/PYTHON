salary_limit: int = 2100

def list_employees(employees: list) -> list:
    high_salary_employees: list = [emp for emp in employees if emp['salary'] > salary_limit]
    return high_salary_employees

employees_data = [
        {'name': 'Erika','age': 19,'salary': 2000},
        {'name': 'Luis','age': 21,'salary': 2400},
        {'name': 'Ana', 'age': 22, 'salary': 2500}
    ]   

result = list_employees(employees_data)
print('Employes with salary greater than', result, ':')