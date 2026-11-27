# Name: KURT PALAVINO
# Section: IV-BSIT B
# Activity: P1 - Student Grade Calculator


PASSING_GRADE = 75


def read_grade(prompt):
    while True:
        try:
            grade = float(input(prompt))
            if 0 <= grade <= 100:
                return grade
            print("Grade must be from 0 to 100. Try again.")
        except ValueError:
            print("Please enter a number. Try again.")


def get_grades():
    while True:
        try:
            count = int(input("How many grades will you enter? "))
            if count > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a whole number.")

    grades = []
    for number in range(1, count + 1):
        grades.append(read_grade(f"Enter grade {number}: "))
    return grades


def compute_average(grades):
    return sum(grades) / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def get_status(grades):
    if compute_average(grades) >= PASSING_GRADE:
        return "PASSED"
    return "FAILED"


def show_results(grades):
    average = compute_average(grades)
    print("\n----- RESULTS -----")
    print(f"Grades : {grades}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {get_highest(grades)}")
    print(f"Lowest : {get_lowest(grades)}")
    print(f"Status : {get_status(grades)}")


def show_menu():
    print("\n===== STUDENT GRADE CALCULATOR =====")
    print("1. Enter grades")
    print("2. View results")
    print("3. Exit")


def main():
    grades = []
    while True:
        show_menu()
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            grades = get_grades()
            print("Grades saved.")
        elif choice == "2":
            if grades:
                show_results(grades)
            else:
                print("No grades yet. Choose option 1 first.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()

# Local vs global variable:
# A global variable is created outside of any function and can be read anywhere in the file.
# In my program, PASSING_GRADE is global, so get_status() can use it without receiving it as a parameter.
# A local variable is created inside a function and only exists while that function runs.
# For example, average inside show_results() and grades inside get_grades() are local,
# so other functions cannot see them unless they are passed as arguments or returned.
