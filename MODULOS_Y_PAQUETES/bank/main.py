import bank

# create customers
customer1 = bank.customer.Customer("Olivia Pérez", 1)
customer2 = bank.customer.Customer("Gema Gómez", 2)

# create accounts
account1 = bank.account.Account("001", "Brandon Torres", 2000)
account2 = bank.account.Account("002", "Luna Marquez", 1400)


# Asociar cuentas a clientes
customer1.add_account(account1)
customer2.add_account(account2)

# Opreaciones
print(account1.deposit(100))
print(account2.withdraw(300))

print(bank.transactions.transfer(account1, account2, 200))

# Reporte de clientes
bank.reports.customer_report(customer1)
bank.reports.customer_report(customer2)

# Préstamos 
interest = bank.loans.calculate_interest(10000, 5, 2)
print(f"Interés de préstamo: {interest}")