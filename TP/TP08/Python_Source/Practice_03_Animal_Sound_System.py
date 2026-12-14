# CHHEAN Ravy | e20241154 | I3-AMS
# TP 8 | Practice 3 — Animal Sound System

class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return "Animal sound"

class Dog(Animal):
    def sound(self):
        return "Woof woof"

class Cat(Animal):
    def sound(self):
        return "Meow meow"

class Cow(Animal):
    def sound(self):
        return "Moo moo"

class Duck(Animal):
    def sound(self):
        return "Quack quack"

class Lion(Animal):
    def sound(self):
        return "Roar"

def make_sound(animal):
    return animal.sound()

animals = [Dog("Dog"), Cat("Cat"), Cow("Cow"), Duck("Duck"), Lion("Lion")]
for animal in animals:
    print(f"{animal.name}: {make_sound(animal)}")
assert [make_sound(a) for a in animals] == ["Woof woof", "Meow meow", "Moo moo", "Quack quack", "Roar"]
