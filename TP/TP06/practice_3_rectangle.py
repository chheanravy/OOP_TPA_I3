"""TP-06 Practice 3: Rectangle Dimension Management"""


class Rectangle:
    def __init__(self, length, width):
        self.__length = 1
        self.__width = 1
        self.set_length(length)
        self.set_width(width)

    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    def set_length(self, length):
        if length <= 0:
            raise ValueError("Length must be positive.")
        self.__length = length

    def set_width(self, width):
        if width <= 0:
            raise ValueError("Width must be positive.")
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def __str__(self):
        return (
            f"Length : {self.__length}\n"
            f"Width : {self.__width}\n"
            f"Area : {self.area()}\n"
            f"Perimeter : {self.perimeter()}"
        )


def practice_3():
    print("=== Practice 3: Rectangle Dimension Management ===\n")
    r = Rectangle(10, 5)
    print(r, "\n")

    r.set_length(12)
    r.set_width(4)
    print("After changing dimensions:")
    print(r, "\n")

    try:
        r.set_width(-3)
    except ValueError as err:
        print("Error:", err)
    print()


if __name__ == "__main__":
    practice_3()
