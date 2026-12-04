
import sqlite3

# Database connection
def connect_db():
    return sqlite3.connect("students.db")

def get_valid_id():
    while True:
        try:
            student_id = int(input("Enter Student ID: "))
            if student_id > 0:
                return student_id
            else:
                print("ID must be greater than 0!")
        except ValueError:
            print("Please enter a valid ID!")
# 1. Add Student
def add_student():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter Name: ")

    while True:
        try:
            age = int(input("Enter Age: "))
            if age > 0:
                break
            else:
                print("Age must be greater than 0!")
        except ValueError:
            print("Please enter a valid number!")

    branch = input("Enter Branch: ")

    while True:
        email = input("Enter Email: ")
        if "@" in email and "." in email:
            break
        else:
            print("Please enter a valid email!")

    cursor.execute("""
    INSERT INTO students (name, age, branch, email)
    VALUES (?, ?, ?, ?)
    """, (name, age, branch, email))

    conn.commit()
    conn.close()

    print("Student Added Successfully!")

    
# 2. View Students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        print("-" * 85)
        print(f"{'ID':<5}{'Name':<15}{'Age':<8}{'Branch':<12}{'Email':<30}")
        print("-" * 85)

        for student in students:
            print(f"{student[0]:<5}{student[1]:<15}{student[2]:<8}{student[3]:<12}{student[4]:<30}")

        print("-" * 85)
    else:
        print("No Students Found!")

    conn.close()

# 3. Search Student

def search_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = get_valid_id()

    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()

    if student:
        print("-" * 85)
        print(f"{'ID':<5}{'Name':<15}{'Age':<8}{'Branch':<12}{'Email':<30}")
        print("-" * 85)

        print(f"{student[0]:<5}{student[1]:<15}{student[2]:<8}{student[3]:<12}{student[4]:<30}")

        print("-" * 85)
    else:
        print("Student Not Found!")

    conn.close()



# 4. Update Student
def update_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = get_valid_id()
    name = input("Enter New Name: ")

    while True:
        try:
            age = int(input("Enter New Age: "))
            if age > 0:
                break
            else:
                print("Age must be greater than 0!")
        except ValueError:
            print("Please enter a valid number!")

    branch = input("Enter New Branch: ")

    while True:
        email = input("Enter New Email: ")
        if "@" in email and "." in email:
            break
        else:
            print("Please enter a valid email!")

    cursor.execute("""
    UPDATE students
    SET name=?, age=?, branch=?, email=?
    WHERE id=?
    """, (name, age, branch, email, student_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student Updated Successfully!")
    else:
        print("Student Not Found!")

    conn.close()



# 5. Delete Student


def delete_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = get_valid_id()

    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    student = cursor.fetchone()

    if student:
        print("-" * 85)
        print(f"{'ID':<5}{'Name':<15}{'Age':<8}{'Branch':<12}{'Email':<30}")
        print("-" * 85)
        print(f"{student[0]:<5}{student[1]:<15}{student[2]:<8}{student[3]:<12}{student[4]:<30}")
        print("-" * 85)

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
            conn.commit()
            print("Student Deleted Successfully!")
        else:
            print("Deletion Cancelled!")
    else:
        print("Student Not Found!")

    conn.close()



# Main Menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
