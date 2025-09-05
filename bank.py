"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""

class BankAccount:

    def __init__(self,name,balance=1000):
        self.name = name
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount

    def withdraw (self,amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Insufficient funds")

    def current_balance(self):
        return self.balance
    
acc = BankAccount("Blaise")
acc.deposit(300)
acc.withdraw(4000)
print(acc.current_balance())
        
