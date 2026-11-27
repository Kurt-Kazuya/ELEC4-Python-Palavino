# Name: KURT PALAVINO
# Section: IV-BSIT B
# Activity: P3 - Student Record Manager


students = []
name_keys = set()


def add_student():
    name = input("Enter student name: ").strip().title()
    if name == "":
        print("Name cannot be empty.")
    elif name.lower() in name_keys:
        print(f"{name} is already in the list.")
    else:
        students.append(name)
        name_keys.add(name.lower())
        print(f"{name} added.")


def remove_student():
    name = input("Enter name to remove: ").strip().lower()
    for student in students:
        if student.lower() == name:
            students.remove(student)
            name_keys.remove(name)
            print(f"{student} removed.")
            return
    print("Student not found.")


def search_student():
    keyword = input("Enter name or part of name: ").strip().lower()
    results = [student for student in students if keyword in student.lower()]
    if results:
        print("Found:")
        for student in results:
            print(f"- {student}")
    else:
        print("No match found.")


def display_students():
    if not students:
        print("No students yet.")
        return
    print("\n----- STUDENT LIST -----")
    for number, student in enumerate(sorted(students), start=1):
        print(f"{number}. {student}")
    print(f"Total students: {len(students)}")


def show_menu():
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add student")
    print("2. Remove student")
    print("3. Search student")
    print("4. Display all students")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()

# List vs set:
# A list keeps items in order, allows duplicates, and lets me access items by position.
# A set has no order and automatically ignores duplicates, and checking "in" a set is very fast.
# I used the list called students to store the names so I can sort, number, and display them.
# I used the set called name_keys to store the lowercase names, so I can quickly check
# if "Juan Cruz" and "juan cruz" are the same student before adding.
