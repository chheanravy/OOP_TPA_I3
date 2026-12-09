"""TP-06 Practice 4: Mobile Phone Management"""


class MobilePhone:
    def __init__(self, brand, model, battery):
        if not 0 <= battery <= 100:
            raise ValueError("Battery must be between 0 and 100.")
        self.__brand = brand
        self.__model = model
        self.__battery = battery

    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    def charge(self, amount):
        if amount <= 0:
            raise ValueError("Charge amount must be positive.")
        if self.__battery + amount > 100:
            raise ValueError("Cannot charge beyond 100%.")
        self.__battery += amount

    def use_battery(self, amount):
        if amount <= 0:
            raise ValueError("Usage amount must be positive.")
        if amount > self.__battery:
            raise ValueError("Battery cannot go below 0%.")
        self.__battery -= amount

    def __str__(self):
        return (
            f"Brand : {self.__brand}\n"
            f"Model : {self.__model}\n"
            f"Battery : {self.__battery}%"
        )


def practice_4():
    print("=== Practice 4: Mobile Phone Management ===\n")
    phone = MobilePhone("Samsung", "Galaxy S24", 80)
    print(phone, "\n")

    phone.charge(10)
    print("Charging : 10%")
    print(f"New Battery : {phone.get_battery()}%\n")

    phone.use_battery(40)
    print(f"After using 40%: {phone.get_battery()}%\n")

    for action, amount in (("charge", 80), ("use_battery", 90)):
        try:
            getattr(phone, action)(amount)
        except ValueError as err:
            print(f"Error ({action} {amount}):", err)
    print()


if __name__ == "__main__":
    practice_4()
