
from Student import avg, max, min, student_status


def main():
    name = input("Enter student name: ")

    grades = []

    number = int(input("How many grades? "))

    for i in range(number):
        grade = float(input(f"Enter grade {i + 1}: "))
        grades.append(grade)

    average = avg(grades)
    maximum = max(grades)
    minimum = min(grades)
    status = student_status(grades)

    print("\nStudent:", name)
    print("Avg =", average)
    print("Max =", maximum)
    print("Min =", minimum)
    print("Status =", status)


if __name__ == "__main__":
    main()