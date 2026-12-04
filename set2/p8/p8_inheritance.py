# Name: YOUR FULL NAME
# Section: IV-BSIT X
# Activity: P8 - Inheritance and Polymorphism
# Date: December 3, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}, {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(f"Hi, I am {self.name}, a {self.course} student. My ID is {self.student_id}.")


class Teacher(Person):
    def __init__(self, name, age, subject, years_teaching):
        super().__init__(name, age)
        self.subject = subject
        self.years_teaching = years_teaching

    def introduce(self):
        print(f"Good day! I am {self.name}. I have been teaching {self.subject} for {self.years_teaching} years.")


class Staff(Person):
    def __init__(self, name, age, office):
        super().__init__(name, age)
        self.office = office

    def introduce(self):
        print(f"Hello, I am {self.name} and I work at the {self.office}.")


def main():
    people = [
        Person("Carlo Bautista", 30),
        Student("Juan Dela Cruz", 21, "2023-0001", "BSIT"),
        Student("Maria Santos", 20, "2023-0002", "BSCS"),
        Teacher("Mr. Ramos", 35, "Python Programming", 8),
        Staff("Ms. Lopez", 28, "Registrar's Office"),
    ]

    print("===== EVERYONE INTRODUCES THEMSELVES =====")
    for person in people:
        print(f"[{type(person).__name__}] ", end="")
        person.introduce()


main()

# How this program shows inheritance and polymorphism:
# Student, Teacher, and Staff inherit from Person, so they get name and age without rewriting them.
# Each child class calls super().__init__() to let Person set name and age, then adds its own attributes.
# Each child also overrides introduce(), so the same method gives a different message for each class.
# Polymorphism is shown in the for loop: all objects are in one list and I just call person.introduce(),
# and Python automatically runs the correct version based on the object's class.
