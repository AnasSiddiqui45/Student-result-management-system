# Student Result Management System
roll_numbers = []
names = []
marks_list = []   # list of lists


def calculate_percentage(marks):
    total = 0
    for m in marks:
        total += m
    return total / len(marks)


def calculate_grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 75:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"


def add_student():
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")

    marks = []
    for i in range(5):
        mark = int(input(f"Enter marks of subject {i+1}: "))
        marks.append(mark)

    roll_numbers.append(roll)
    names.append(name)
    marks_list.append(marks)

    print("Student added successfully\n")


def display_all():
    if len(roll_numbers) == 0:
        print("No records found\n")
        return

    for i in range(len(roll_numbers)):
        percent = calculate_percentage(marks_list[i])
        grade = calculate_grade(percent)

        print("Roll:", roll_numbers[i])
        print("Name:", names[i])
        print("Percentage:", percent)
        print("Grade:", grade)
        print("Status:", "Pass" if grade != "F" else "Fail")
        print("-" * 30)


def search_student():
    roll = int(input("Enter roll number to search: "))

    for i in range(len(roll_numbers)):
        if roll_numbers[i] == roll:
            percent = calculate_percentage(marks_list[i])
            grade = calculate_grade(percent)

            print("Name:", names[i])
            print("Marks:", marks_list[i])
            print("Percentage:", percent)
            print("Grade:", grade)
            return

    print("Student not found\n")


# Main Loop
while True:
    print("\n--- Student Result System ---")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_all()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")
