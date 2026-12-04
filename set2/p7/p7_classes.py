# Name: YOUR FULL NAME
# Section: IV-BSIT X
# Activity: P7 - Student Management System with Classes
# Date: December 2, 2026


class Student:
    school = "College of Computing Sciences"

    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
            return True
        print(f"Invalid grade {grade} for {self.name}. Grade must be from 0 to 100.")
        return False

    def update_info(self, name=None, course=None):
        if name:
            self.name = name
        if course:
            self.course = course

    def display(self):
        print(f"{self.student_id} | {self.name:<16} | {self.course:<8} | Grade: {self.__grade}")


class Subject:
    def __init__(self, code, title, units):
        self.code = code
        self.title = title
        self.units = units

    def display(self):
        print(f"{self.code} - {self.title} ({self.units} units)")


class Section:
    def __init__(self, name, adviser, subject):
        self.name = name
        self.adviser = adviser
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection: {self.name}   Adviser: {self.adviser}")
        print("Subject: ", end="")
        self.subject.display()
        print("-" * 55)
        for student in self.students:
            student.display()
        print(f"Total students: {len(self.students)}")


def main():
    subject = Subject("ELEC 4", "Python Programming", 3)
    section = Section("BSIT 4-A", "Mr. Ferrer", subject)

    student1 = Student("2023-0001", "Juan Dela Cruz", "BSIT", 88)
    student2 = Student("2023-0002", "Maria Santos", "BSIT", 92)
    student3 = Student("2023-0003", "Pedro Reyes", "BSIT", 79)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print(f"School: {Student.school}")
    print("\n===== BEFORE UPDATE =====")
    section.list_students()

    print("\n===== UPDATING PEDRO REYES =====")
    student3.update_info(name="Pedro M. Reyes", course="BSCS")
    student3.set_grade(150)
    student3.set_grade(85)
    print(f"Pedro's grade is now {student3.get_grade()}")

    try:
        print(student3.__grade)
    except AttributeError:
        print("__grade is private, so it can only be read using get_grade().")

    print("\n===== AFTER UPDATE =====")
    section.list_students()


main()
