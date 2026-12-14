# CHHEAN Ravy | e20241154 | I3-AMS
# TP 8 | Practice 5 — Vector Mathematics

class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

v1, v2 = Vector2D(2, 3), Vector2D(4, 5)
print("v1:", v1, "v2:", v2)
print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Multiplication:", v1 * 2)
assert str(v1 + v2) == "(6, 8)"
assert str(v1 - v2) == "(-2, -2)"
assert str(v1 * 2) == "(4, 6)"
assert str(v1) == "(2, 3)"
