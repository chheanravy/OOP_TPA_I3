# CHHEAN Ravy | e20241154 | I3-AMS
# TP 8 | Practice 4 — Student Information System

class Student:
    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = list(grades)

    def __str__(self):
        return f"Name: {self.name} | ID: {self.student_id} | Grades: {self.grades}"

    def __len__(self):
        return len(self.grades)

    def __repr__(self):
        return f"Student({self.name!r}, {self.student_id!r}, {self.grades!r})"

    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0

student = Student("Dara", "S001", [80, 90, 85, 95])
print(student)
print("Number of grades:", len(student))
print("Average grade:", student.average())
print("Representation:", repr(student))
assert len(student) == 4 and student.average() == 87.5
assert repr(student) == "Student('Dara', 'S001', [80, 90, 85, 95])"
