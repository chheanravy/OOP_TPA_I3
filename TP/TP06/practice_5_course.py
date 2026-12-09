"""TP-06 Practice 5: Course Registration System"""


class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    def get_course_name(self):
        return self.__course_name

    def get_course_code(self):
        return self.__course_code

    def add_student(self, name):
        if name in self.__students:
            raise ValueError(f"{name} is already registered.")
        self.__students.append(name)

    def remove_student(self, name):
        if name not in self.__students:
            raise ValueError(f"{name} is not registered.")
        self.__students.remove(name)

    def student_count(self):
        return len(self.__students)

    def display_students(self):
        print("Registered Students :")
        for i, name in enumerate(self.__students, start=1):
            print(f"{i}. {name}")
        print()
        print(f"Total Students : {self.student_count()}")

    def __str__(self):
        return (
            f"Course : {self.__course_name}\n"
            f"Course Code : {self.__course_code}"
        )


def practice_5():
    print("=== Practice 5: Course Registration System ===\n")
    course = Course("Advanced Programming", "APDS-06")
    for s in ("Visal", "Dara", "Sna", "Lina", "Vanna"):
        course.add_student(s)

    print(course, "\n")
    course.display_students()
    print()

    try:
        course.add_student("Dara")
    except ValueError as err:
        print("Error:", err)

    course.remove_student("Lina")
    print("\nAfter removing Lina:")
    course.display_students()
    print()


if __name__ == "__main__":
    practice_5()
