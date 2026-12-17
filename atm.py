
class ATM:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Account Holder:", self.name)
        print("Available Balance:", self.balance)


user1 = ATM("Samiksha", 5000)

user1.check_balance()
user1.deposit(1000)
user1.withdraw(500)
user1.check_balance()
