# Name: YOUR FULL NAME
# Section: IV-BSIT X
# Activity: P6 - Recursion Toolkit
# Date: December 1, 2026


# Base case: n is 0 or 1, return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n is 1 or 2, return 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n <= 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0, return 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: the list is empty, return False / the first item is the target, return True
# Recursive call: search(items[1:], target) checks the rest of the list
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_number(prompt, lowest, highest):
    while True:
        try:
            number = int(input(prompt))
            if lowest <= number <= highest:
                return number
            print(f"Please enter a number from {lowest} to {highest}.")
        except ValueError:
            print("Please enter a whole number.")


def show_menu():
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of 1 to n")
    print("4. Search a list")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            n = read_number("Enter n (0-100): ", 0, 100)
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            n = read_number("Enter n (1-30): ", 1, 30)
            terms = [fibonacci(i) for i in range(1, n + 1)]
            print(f"Fibonacci number #{n} is {fibonacci(n)}")
            print(f"First {n} terms: {terms}")
        elif choice == "3":
            n = read_number("Enter n (0-500): ", 0, 500)
            print(f"Sum of 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            items = input("Enter the list items separated by spaces: ").split()
            target = input("Enter the value to search: ").strip()
            if search(items, target):
                print(f"{target} is in the list.")
            else:
                print(f"{target} is NOT in the list.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()
