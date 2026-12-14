# CHHEAN Ravy | e20241154 | I3-AMS
# TP 9 | Practice 5 — Employee and Department System

class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

class Department:
    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    def add_employee(self, employee):
        if self.find_employee(employee.employee_id) is None:
            self.employees.append(employee)

    def remove_employee(self, employee_id):
        employee = self.find_employee(employee_id)
        if employee is None:
            return False
        self.employees.remove(employee)
        return True

    def calculate_total_salary(self):
        return sum(employee.salary for employee in self.employees)

    def find_employee(self, employee_id):
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee
        return None

class Company:
    def __init__(self):
        self.departments = []

    def add_department(self, department):
        if department not in self.departments:
            self.departments.append(department)

it, finance = Department("IT"), Department("Finance")
e1 = Employee("E001", "Dara", 500)
e2 = Employee("E002", "Sokha", 700)
e3 = Employee("E003", "Bopha", 800)
for employee in [e1,e2,e3]:
    it.add_employee(employee)
finance.add_employee(Employee("E004", "Sophea", 600))
company = Company()
company.add_department(it)
company.add_department(finance)
print("Departments:", [d.department_name for d in company.departments])
print("IT total salary:", it.calculate_total_salary())
found = it.find_employee("E002")
print("Found:", found.name if found else "Not found")
assert found is e2 and it.calculate_total_salary() == 2000
removed = it.remove_employee("E001")
print("Removed E001:", removed)
print("New IT total salary:", it.calculate_total_salary())
assert removed and it.find_employee("E001") is None
assert it.calculate_total_salary() == 1500 and len(company.departments) == 2
