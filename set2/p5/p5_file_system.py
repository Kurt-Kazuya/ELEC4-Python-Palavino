# Name: YOUR FULL NAME
# Section: IV-BSIT X
# Activity: P5 - Student Information File System
# Date: November 30, 2026

FILE_NAME = "students.txt"


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "section": parts[2],
                        "average": float(parts[3]),
                    })
    except FileNotFoundError:
        print("No saved records yet. Starting with an empty list.")
    return students


def to_line(student):
    return f"{student['id']},{student['name']},{student['section']},{student['average']}\n"


def append_student(student):
    with open(FILE_NAME, "a") as file:
        file.write(to_line(student))


def save_all(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(to_line(student))


def read_average(prompt):
    while True:
        try:
            average = float(input(prompt))
            if 0 <= average <= 100:
                return average
            print("Average must be from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def find_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def add_student(students):
    student_id = input("Student ID: ").strip()
    if find_student(students, student_id):
        print("That ID already exists.")
        return
    student = {
        "id": student_id,
        "name": input("Full name: ").strip(),
        "section": input("Course/Section: ").strip(),
        "average": read_average("General average: "),
    }
    students.append(student)
    append_student(student)
    print("Student saved.")


def display_student(student):
    print(f"{student['id']:<10} {student['name']:<22} {student['section']:<12} {student['average']:.2f}")


def display_all(students):
    if not students:
        print("No records found.")
        return
    print(f"\n{'ID':<10} {'NAME':<22} {'SECTION':<12} AVERAGE")
    for student in students:
        display_student(student)
    print(f"Total records: {len(students)}")


def search_student(students):
    student = find_student(students, input("Enter student ID: ").strip())
    if student:
        display_student(student)
    else:
        print("Student not found.")


def update_student(students):
    student = find_student(students, input("Enter student ID to update: ").strip())
    if not student:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    name = input(f"Full name ({student['name']}): ").strip()
    section = input(f"Course/Section ({student['section']}): ").strip()
    if name:
        student["name"] = name
    if section:
        student["section"] = section
    if input("Update average? (y/n): ").strip().lower() == "y":
        student["average"] = read_average("New general average: ")

    save_all(students)
    print("Student updated.")


def show_menu():
    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search by ID")
    print("4. Update student")
    print("5. Exit")


def main():
    students = load_students()
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()
