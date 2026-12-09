"""TP-07 Practice 4: Banking System (single inheritance + overriding)"""


class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount


class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate  # in percent

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100


class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):  # overridden: allows overdraft
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")
        self.balance -= amount


if __name__ == "__main__":
    savings = SavingsAccount("Visal", 2000, 5)
    print("Savings Account")
    print(f"Owner : {savings.owner}")
    print(f"Balance : {savings.balance}")
    print(f"Interest Rate : {savings.interest_rate}%")
    print(f"Interest : {savings.calculate_interest():.0f}")

    print()
    current = CurrentAccount("Dara", 2000, 500)
    print("Current Account")
    print(f"Owner : {current.owner}")
    print(f"Balance : {current.balance}")
    print(f"Overdraft Limit : {current.overdraft_limit}")

    print("\n--- Tests ---")
    current.withdraw(2300)
    print(f"Current after withdrawing 2300 (overdraft): {current.balance}")
    try:
        current.withdraw(1000)
    except ValueError as err:
        print("Current Error:", err)
    try:
        savings.withdraw(5000)
    except ValueError as err:
        print("Savings Error:", err)
