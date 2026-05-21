# The BankCustomer Class (Logic & Math)
# This is a bit more advanced because it uses numbers, 
# but it’s the best way to understand why self is so important.
# Attributes: name, balance.
# Methods: * deposit(amount): Adds money to self.balance.
# withdraw(amount): Subtracts money from self.balance (if they have enough!).
class bank_customer:
    def __init__(self, name, balance):
        self.name=name
        self.balance=int(balance)
    def deposit(self, amount):
        self.balance+=amount
        return f"Deposited:{amount}, and Your current balance: {self.balance}."
    def withdraw(self, amount1):
        if amount1<=self.balance:
            self.balance-=amount1
            return f"You have enough money in your bank account. Amount of money, left in your account is {self.balance} "
        else:
            return f"There is not enough money in your bank account"
        
customer1=bank_customer('Salohiddin', '2000')
print(customer1.name)
print(customer1.balance)
print(customer1.deposit(500))
print(customer1.withdraw(1500))