"""TP-06 Practice 2: Product Inventory System"""


class Product:
    def __init__(self, name, price, quantity):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def add_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity to add must be positive.")
        self.__quantity += quantity

    def remove_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity to remove must be positive.")
        if quantity > self.__quantity:
            raise ValueError("Not enough stock available.")
        self.__quantity -= quantity

    def total_value(self):
        return self.__price * self.__quantity

    def __str__(self):
        return (
            f"Product : {self.__name}\n"
            f"Price : {self.__price}\n"
            f"Quantity : {self.__quantity}\n"
            f"Total Inventory Value : {self.total_value()}"
        )


def practice_2():
    print("=== Practice 2: Product Inventory System ===\n")
    products = [
        Product("Laptop", 800, 5),
        Product("Mouse", 15, 40),
        Product("Keyboard", 45, 20),
    ]
    for p in products:
        print(p)
        print()

    products[0].add_stock(3)
    products[0].remove_stock(2)
    print("After adding 3 and removing 2 laptops:")
    print(products[0], "\n")

    try:
        products[1].remove_stock(100)
    except ValueError as err:
        print("Error:", err)
    print()


if __name__ == "__main__":
    practice_2()
