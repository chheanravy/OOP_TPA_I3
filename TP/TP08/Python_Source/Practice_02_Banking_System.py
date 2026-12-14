# CHHEAN Ravy | e20241154 | I3-AMS
# TP 8 | Practice 2 — Banking System

from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def check_balance(self):
        return self.balance

class SavingAccount(BankAccount):
    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

class CurrentAccount(BankAccount):
    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

for account in [SavingAccount(1000), CurrentAccount(500)]:
    initial = account.check_balance()
    print(type(account).__name__)
    print("Initial balance:", initial)
    deposited = account.deposit(200)
    withdrawn = account.withdraw(100)
    bad_deposit = account.deposit(-20)
    bad_withdrawal = account.withdraw(2000)
    print("Deposit 200:", deposited)
    print("Withdraw 100:", withdrawn)
    print("Deposit -20:", bad_deposit)
    print("Withdraw 2000:", bad_withdrawal)
    print("Final balance:", account.check_balance(), "\n")
    assert deposited and withdrawn
    assert not bad_deposit and not bad_withdrawal
    assert not account.withdraw(-10)
    assert account.check_balance() == initial + 100
