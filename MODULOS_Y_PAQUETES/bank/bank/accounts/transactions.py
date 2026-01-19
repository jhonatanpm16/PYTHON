# bank/accounts/transactions.py

def transfer(source_account, destination_account, amount):
    if source_account.balance >= amount:
        source_account.withdraw(amount)
        destination_account.deposit(amount)
        return f"Transferencia de {amount} realizada con exito"
    else:
        return f"Fondos insuficientes para transferir"