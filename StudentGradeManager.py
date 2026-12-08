
# Student Grade Manager

students = []


# Function 1: Calculate Grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function 2: Add Student
def add_student():
    name = input("Enter student name: ")
    mark = float(input("Enter student mark: "))

    if mark < 0 or mark > 100:
        print("Enter marks between 0 and 100")
    else:
        grade = get_grade(mark)
        students.append([name, mark, grade])
        print("Student added successfully!")


# Function 3: Show Results
def show_results():
    if len(students) == 0:
        print("No students added yet!")
    else:
        print("\n===== STUDENT RESULTS =====")

        for student in students:
            print(student[0], student[1], student[2])

        marks = []

        for student in students:
            marks.append(student[1])

        average = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)

        print("---------------------------")
        print("Average:", round(average, 2))
        print("Highest:", highest)
        print("Lowest:", lowest)


# Function 4: Main Menu
while True:
    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Program ended!")
        break

    else:
        print("Invalid choice!")
