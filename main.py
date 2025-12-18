import csv
import os

FILE_NAME = "students.csv"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll No", "Name", "Maths", "Physics", "Chemistry", "Total", "Percentage", "Grade"])


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    try:
        maths = int(input("Enter Maths Marks: "))
        physics = int(input("Enter Physics Marks: "))
        chemistry = int(input("Enter Chemistry Marks: "))
    except ValueError:
        print("❌ Please enter valid marks!")
        return

    total = maths + physics + chemistry
    percentage = total / 3
    grade = calculate_grade(percentage)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, maths, physics, chemistry, total, f"{percentage:.2f}", grade])

    print("✅ Student record added successfully!")


def view_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print("\t".join(row))


def main_menu():
    while True:
        print("\n===== Student Result Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("👋 Exiting Program")
            break
        else:
            print("❌ Invalid choice!")


main_menu()