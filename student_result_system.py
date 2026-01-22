# sen201-assignment
Student Result Management System - Python project for SEN 201
students = []

def add_student():
    name = input("Enter student name: ")
    score = float(input("Enter student score: "))
    students.append({"name": name, "score": score})
    print("Student added successfully.")

def display_students():
    if not students:
        print("No student records found.")
        return
    for student in students:
        print(f"Name: {student['name']}, Score: {student['score']}")

def calculate_average():
    if not students:
        print("No student records to calculate average.")
        return
    total = sum(student["score"] for student in students)
    average = total / len(students)
    print(f"Average Score: {average}")

while True:
    print("\nStudent Result Management System")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Calculate Average Score")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        print("Exiting system...")
        break
    else:
        print("Invalid option. Try again.")
