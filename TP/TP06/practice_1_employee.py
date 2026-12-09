"""TP-06 Practice 1: Employee Salary Management"""


class Employee:
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = 0
        self.set_salary(salary)  # reuse validation

    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if not isinstance(new_salary, (int, float)):
            raise TypeError("Salary must be a number.")
        if new_salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = new_salary

    def display_info(self):
        print(self)

    def __str__(self):
        return (
            f"Employee Name : {self.__name}\n"
            f"Position : {self.__position}\n"
            f"Salary : {self.__salary}"
        )


def practice_1():
    print("=== Practice 1: Employee Salary Management ===\n")
    employees = [
        Employee("Visal", "Lecturer", 800),
        Employee("Dara", "Developer", 1000),
        Employee("Sna", "Designer", 900),
    ]
    for e in employees:
        e.display_info()
        print()

    try:
        employees[0].set_salary(-50)
    except ValueError as err:
        print("Error:", err)
    print()


if __name__ == "__main__":
    practice_1()
