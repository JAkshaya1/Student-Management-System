students = {}

def add_student():
    name = input("Enter student name: ")
    marks = input("Enter student marks: ")

    students[name] = marks
    print("Student added successfully!\n")


def display_students():
    if len(students) == 0:
        print("No student records found.\n")
    else:
        print("\nStudent Records:")
        for name, marks in students.items():
            print(f"Name: {name}, Marks: {marks}")
        print()


def search_student():
    name = input("Enter student name to search: ")

    if name in students:
        print(f"{name} found with marks: {students[name]}\n")
    else:
        print("Student not found.\n")


while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.\n")