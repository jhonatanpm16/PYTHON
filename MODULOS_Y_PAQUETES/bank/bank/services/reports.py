# bank/services/reports.py

def customer_report(customer):
    print(f"Reporte del cliente {customer.name}")
    for account in customer.accounts:
        print(f"- Cuenta {account.number}, Saldo {account.balance}")