print("Hello from Python Doker App!")
print("My first Docker Image using GitHub Actions")


students = []


def add_student():
    name = input("Enter student name: ")

    grades = []
    for i in range(3):
        grade = float(input(f"Enter subject {i + 1} grade: "))
        grades.append(grade)

    student = {
        "name": name,
        "grades": grades
    }

    students.append(student)
    print("Student added successfully!")


def show_students():
    if not students:
        print("No students found.")
        return

    for student in students:
        average = sum(student["grades"]) / len(student["grades"])

        print("\nName:", student["name"])
        print("Grades:", student["grades"])
        print("Average:", round(average, 2))


def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            average = sum(student["grades"]) / len(student["grades"])
            print("Student found:", student["name"])
            print("Average:", round(average, 2))
            return

    print("Student not found.")


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def show_top_student():
    if not students:
        print("No students available.")
        return

    top_student = max(
        students,
        key=lambda s: sum(s["grades"]) / len(s["grades"])
    )

    average = sum(top_student["grades"]) / len(top_student["grades"])

    print("Top Student:", top_student["name"])
    print("Average:", round(average, 2))
    print("Grade:", get_grade(average))


def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Search Student")
        print("4. Show Top Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_top_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()