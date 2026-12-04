
import sqlite3

# Database connection
def connect_db():
    return sqlite3.connect("students.db")


# 1. Add Student
def add_student():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    branch = input("Enter Branch: ")
    email = input("Enter Email: ")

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
        for student in students:
            print(student)
    else:
        print("No Students Found!")

    conn.close()


# 3. Search Student
def search_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Found:", student)
    else:
        print("Student Not Found!")

    conn.close()


# 4. Update Student
def update_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID: "))

    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    branch = input("Enter New Branch: ")
    email = input("Enter New Email: ")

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

    student_id = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student Deleted Successfully!")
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
