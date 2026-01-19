class Customer:
    def __init__(self, name, id_customer):
        self.name = name
        self.id_customer = id_customer
        self.accounts = []
        
    def add_account(self, customer):
        self.accounts.append(customer)
        
    def list_accounts(self):
        return [f"Cuenta {c.number} - Saldo: {c.balance}" for c in self.accounts]