"""TP-07 Practice 1: Employee Management System (single inheritance + overriding)"""


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Employee : {self.name}")
        print(f"Salary : {self.salary}")


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display_info(self):
        super().display_info()
        print(f"Department : {self.department}")


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_info(self):
        super().display_info()
        print(f"Programming Language : {self.programming_language}")


if __name__ == "__main__":
    manager = Manager("Visal", 1500, "Data Science")
    developer = Developer("Dara", 1200, "Python")

    manager.display_info()
    print()
    developer.display_info()
