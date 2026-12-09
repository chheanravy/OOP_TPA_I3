"""TP-07 Practice 5: Shape Calculation System (overriding)"""

import math


class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area().")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


if __name__ == "__main__":
    rectangle = Rectangle(10, 5)
    circle = Circle(5)
    triangle = Triangle(8, 6)

    print(f"Rectangle Area : {rectangle.area():g}")
    print(f"Circle Area : {circle.area():.2f}")
    print(f"Triangle Area : {triangle.area():g}")
