# Name: KURT PALAVINO
# Section: IV-BSIT B
# Activity: P2 - Custom Module: student_utils


import student_utils
from student_utils import get_highest, get_lowest
from datetime import datetime


def read_grades():
    while True:
        text = input("Enter grades separated by spaces (example: 85 90 78): ")
        try:
            grades = [float(value) for value in text.split()]
        except ValueError:
            print("Please enter numbers only.")
            continue

        if not grades:
            print("Please enter at least one grade.")
        elif min(grades) < 0 or max(grades) > 100:
            print("Each grade must be from 0 to 100.")
        else:
            return grades


def main():
    print("===== STUDENT GRADE REPORT =====")
    name = input("Student name: ")
    grades = read_grades()

    print("\n----- REPORT -----")
    print(f"Student: {name}")
    print(f"Grades : {grades}")
    print(f"Average: {student_utils.calculate_average(grades):.2f}")
    print(f"Highest: {get_highest(grades)}")
    print(f"Lowest : {get_lowest(grades)}")
    print(f"Status : {student_utils.get_status(grades)}")
    print(f"Generated on: {datetime.now().strftime('%B %d, %Y %I:%M %p')}")


main()
