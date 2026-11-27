# Name: KURT PALAVINO
# Section: IV-BSIT B
# Activity: P2 - Custom Module: student_utils


PASSING_GRADE = 75


def calculate_average(grades):
    return sum(grades) / len(grades)


def get_status(grades):
    if calculate_average(grades) >= PASSING_GRADE:
        return "PASSED"
    return "FAILED"


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


if __name__ == "__main__":
    sample = [80, 90, 70]
    print("Testing student_utils with", sample)
    print("Average:", calculate_average(sample))
    print("Status :", get_status(sample))
    print("Highest:", get_highest(sample))
    print("Lowest :", get_lowest(sample))
