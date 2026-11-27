# Name: KURT PALAVINO
# Section: IV-BSIT B
# Activity: P4 - Safe Menu Program



def divide_numbers():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        result = first / second
    except ValueError:
        print("Error: Please enter numbers only.")
    except ZeroDivisionError:
        print("Error: You cannot divide by zero.")
    else:
        print(f"Result: {first} / {second} = {result:.2f}")
    finally:
        print("Division finished.")


def open_file():
    file_name = input("Enter the file name: ")
    try:
        with open(file_name, "r") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
    else:
        print(f"----- {file_name} -----")
        print(content)
    finally:
        print("File check finished.")


def show_menu():
    print("\n===== SAFE MENU PROGRAM =====")
    print("1. Divide two numbers")
    print("2. Open a file")
    print("3. Exit")


def main():
    while True:
        show_menu()
        try:
            choice = int(input("Choose an option (1-3): "))
        except ValueError:
            print("Invalid choice. Please enter a number from 1 to 3.")
            continue

        if choice == 1:
            divide_numbers()
        elif choice == 2:
            open_file()
        elif choice == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 3.")


main()
