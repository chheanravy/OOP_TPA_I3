"""TP-07 Practice 2: Electronic Device System (multilevel inheritance)"""


class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def device_info(self):
        return f"Brand : {self.brand}\nPrice : {self.price}"


class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)
        self.processor = processor
        self.ram = ram

    def device_info(self):
        return (
            super().device_info()
            + f"\nProcessor : {self.processor}\nRAM : {self.ram}"
        )


class Laptop(Computer):
    def __init__(self, brand, price, processor, ram, battery, weight):
        super().__init__(brand, price, processor, ram)
        self.battery = battery
        self.weight = weight

    def device_info(self):
        return (
            super().device_info()
            + f"\nBattery : {self.battery}\nWeight : {self.weight}"
        )


if __name__ == "__main__":
    laptop = Laptop("Dell", 1200, "Intel Core i7", "16 GB", "8 Hours", "2 KG")
    print(laptop.device_info())
