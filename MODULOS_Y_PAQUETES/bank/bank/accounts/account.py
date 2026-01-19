class Account:
    def __init__(self, number, holder, balance=0):
        self.number = number
        self.holder = holder
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        return f"Depósito exitoso. Saldo actual: {self.balance}"
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Fondos insuficientes"
        self.balance -= amount
        return f"Retiro exitoso. Saldo actual: {self.balance}"
    