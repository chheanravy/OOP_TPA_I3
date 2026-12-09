"""TP-06 Practice 6: Bank Customer Management System"""


class BankCustomer:
    def __init__(self, name, customer_id, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.__name = name
        self.__customer_id = customer_id
        self.__balance = balance

    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    @staticmethod
    def __check_amount(amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")

    def deposit(self, amount):
        self.__check_amount(amount)
        self.__balance += amount

    def withdraw(self, amount):
        self.__check_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount

    def transfer(self, other, amount):
        if not isinstance(other, BankCustomer):
            raise TypeError("Recipient must be a BankCustomer.")
        if other is self or other.get_customer_id() == self.__customer_id:
            raise ValueError("Cannot transfer to the same account.")
        self.__check_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.withdraw(amount)
        other.deposit(amount)

    def __str__(self):
        return (
            f"Customer : {self.__name}\n"
            f"Customer ID : {self.__customer_id}\n"
            f"Balance : {self.__balance}"
        )


def practice_6():
    print("========== BANK CUSTOMER SYSTEM ==========\n")
    visal = BankCustomer("Visal", "C001", 2000)
    dara = BankCustomer("Dara", "C002", 1500)
    sna = BankCustomer("Sna", "C003", 1000)

    print(f"Customer : {visal.get_name()}")
    print(f"Customer ID : {visal.get_customer_id()}")
    print(f"Initial Balance : {visal.get_balance()}\n")

    visal.deposit(500)
    print("Deposit : 500")
    print(f"New Balance : {visal.get_balance()}\n")

    visal.transfer(dara, 300)
    print("Transfer : 300")
    print(f"Remaining Balance : {visal.get_balance()}\n")

    visal.withdraw(200)
    print(f"Withdraw : 200 -> Visal balance: {visal.get_balance()}")
    sna.transfer(visal, 100)
    print(f"Sna -> Visal : 100 -> Sna: {sna.get_balance()}, "
          f"Visal: {visal.get_balance()}")
    print(f"Dara balance: {dara.get_balance()}\n")

    print("--- Invalid operations ---")
    tests = [
        ("Deposit -50", lambda: visal.deposit(-50)),
        ("Withdraw 99999", lambda: visal.withdraw(99999)),
        ("Transfer to self", lambda: visal.transfer(visal, 10)),
        ("Transfer 0", lambda: visal.transfer(dara, 0)),
    ]
    for label, action in tests:
        try:
            action()
        except (ValueError, TypeError) as err:
            print(f"{label}: Error - {err}")

    print("\n--- Final state ---")
    for c in (visal, dara, sna):
        print(c, "\n")

    print("========== TRANSACTION COMPLETED ==========")


if __name__ == "__main__":
    practice_6()
