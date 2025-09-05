class Bank_Account:
    def __init__(self, balance):
        self.__balance = balance # Private
        
    def deposit(self, amount):
        self.__balance += amount
        print(f'New Balance {self.__balance}')
        
my_account = Bank_Account(100)
my_account.deposit(40)

try:
    print(my_account.__balance)
except AttributeError as e:
    print(e)