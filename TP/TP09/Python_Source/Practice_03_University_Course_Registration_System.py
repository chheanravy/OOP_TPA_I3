# CHHEAN Ravy | e20241154 | I3-AMS
# TP 9 | Practice 3 — University Course Registration System

class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

class Teacher:
    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name

class Course:
    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = None
        self.students = []

    def assign_teacher(self, teacher):
        self.teacher = teacher

    def enroll_student(self, student):
        if not any(s.student_id == student.student_id for s in self.students):
            self.students.append(student)

    def show_course_information(self):
        print(f"Course: {self.course_name} ({self.course_code})")
        if self.teacher is not None:
            print(f"Teacher: {self.teacher.teacher_id} | {self.teacher.name}")
        else:
            print("Teacher: Not assigned")
        print("Students:")
        for student in self.students:
            print(student.student_id, student.name)

class University:
    def __init__(self):
        self.courses = []

    def add_course(self, course):
        if not any(c.course_code == course.course_code for c in self.courses):
            self.courses.append(course)

s1, s2 = Student("S001", "Dara"), Student("S002", "Sokha")
t1 = Teacher("T001", "Visal")
c1 = Course("Object-Oriented Programming", "CS301")
c2 = Course("Statistics", "ST301")
c1.assign_teacher(t1)
c1.enroll_student(s1)
c1.enroll_student(s2)
c1.enroll_student(s1)
c2.enroll_student(s1)
university = University()
university.add_course(c1)
university.add_course(c2)
for course in university.courses:
    course.show_course_information()
    print()
assert len(university.courses) == 2
assert c1.teacher is t1 and len(c1.students) == 2
assert c2.students[0] is s1
