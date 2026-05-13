class Account:

 def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

 def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print(f"Deposit of {amount} successful. New balance: {self.__balance}")

        else:
            print("Deposit amount must be positive.")


 def withdraw(self, amount):

        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawal of {amount} successful. New balance: {self.__balance}")

        else:
            print("Invalid withdrawal amount or insufficient funds.")
 def get_balance(self):
        return self.__balance


 class Savings(Account):

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.interest_rate = 0.02
        self.withdraw_limit = 100

    # Overriding the withdraw method
    def withdraw(self, amount):

        if amount > self.withdraw_limit:
            print(f"Withdrawal amount cannot be more than ${self.withdraw_limit}")

        elif 0 < amount <= self.get_balance():
            self._Account__balance -= amount
            print(f"Withdrawal of {amount} successful. New balance: {self.get_balance()}")

        else:
            print("Invalid withdrawal amount or insufficient funds.")

    def apply_interest(self):

        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)

        print(f"Interest of {interest} applied. New balance: {self.get_balance()}")

# Test the Savings account
print("----Savings Account----")

savings = Savings("Alice", 1000)

print(f"Initial balance: {savings.get_balance()}")

savings.deposit(500)

savings.withdraw(50)

savings.withdraw(200)

savings.apply_interest()