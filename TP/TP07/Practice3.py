"""TP-07 Practice 3: University Course System (multiple inheritance)"""


class TheoryCourse:
    def study_theory(self):
        print("Studying mathematical theory.")


class PracticalCourse:
    def do_practice(self):
        print("Performing practical programming.")


class DataScienceCourse(TheoryCourse, PracticalCourse):
    def __init__(self, name):
        self.name = name

    def course_info(self):
        print(f"Course : {self.name}")


if __name__ == "__main__":
    course = DataScienceCourse("Data Science")

    course.study_theory()
    course.do_practice()
    course.course_info()

    print("\nMRO:", [c.__name__ for c in DataScienceCourse.mro()])
