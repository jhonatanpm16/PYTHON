class Order:
    
    @staticmethod
    def verify_amount(amount):
        if amount >=100:
            print(f'Amount must be less than 100: invalid {amount}')
            return False
        print(f'Amount is valid {amount}')
        return True
        
print(Order.verify_amount(150))