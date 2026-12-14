# CHHEAN Ravy | e20241154 | I3-AMS
# TP 9 | Practice 2 — E-Commerce Shopping System

class Product:
    def __init__(self, product_id, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.product_id = product_id
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        if product not in self.products:
            return False
        self.products.remove(product)
        return True

    def calculate_total(self):
        return sum(product.price for product in self.products)

class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.cart = ShoppingCart()

class Order:
    def __init__(self, customer):
        self.customer = customer
        self.products = list(customer.cart.products)
        self.items = [(p.product_id, p.name, p.price) for p in self.products]
        self.total = customer.cart.calculate_total()

    def display(self):
        print(f"Customer: {self.customer.name} ({self.customer.email})")
        for product_id, name, price in self.items:
            print(f"{product_id} | {name} | ${price:.2f}")
        print(f"Total: ${self.total:.2f}")

p1 = Product("P001", "Laptop", 800)
p2 = Product("P002", "Mouse", 20)
p3 = Product("P003", "Keyboard", 50)
customer = Customer("Dara", "dara@example.com")
for product in [p1,p2,p3]:
    customer.cart.add_product(product)
print("Initial cart total:", customer.cart.calculate_total())
removed = customer.cart.remove_product(p2)
assert removed and customer.cart.calculate_total() == 850
print("After removing mouse:", customer.cart.calculate_total())
customer.cart.add_product(p2)
order = Order(customer)
order.display()
assert order.total == 870 and len(order.products) == 3
customer.cart.remove_product(p2)
assert order.total == 870 and len(order.products) == 3
