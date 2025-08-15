class Employee:
    name: str
    age: int
    salary: float
    
    def __init__(self, name:str, age:int, salary:float):
        self.name = name
        self.age = age
        self.salary = salary
        
    def introduce(self) -> str:
        return f'Hola, me llamo {self.name}, tengo {self.age} años'
    
employee = Employee('Juan', 30, 50000.0)
print(employee.introduce())