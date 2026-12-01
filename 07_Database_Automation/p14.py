#Student Management System 
import sqlite3 as s

def connect_database():
    conn = s.connect("studentdb.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            course TEXT,
            age INTEGER
        )
    """)
    conn.commit()
    return conn, cursor

def add_student():
    name = input("Enter the Student Name: ")
    email = input("Enter the Student Email: ")
    course = input("Enter the Student Course: ")
    age = input("Enter the Student Age: ")
    conn, cursor = connect_database()
    cursor.execute("INSERT INTO students (name, email, course, age) VALUES (?, ?, ?, ?)", (name, email, course, age))
    conn.commit()
    conn.close()

def delete_student():
    student_id = input("Enter the Student ID to delete: ")
    conn, cursor = connect_database()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    if cursor.rowcount == 0:
        print("No student details found with the given ID.")
    else:
        print("Student record deleted successfully.")
    conn.commit()
    conn.close()

def view_students():
    conn, cursor = connect_database()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    if not students:
        print("No students found.")
        conn.close()
        return
    print("All Students details: ")
    for student in students:
        print("-------------------------------")
        print(f"ID: {student[0]}, Name: {student[1]}, Email: {student[2]}, Course: {student[3]}, Age: {student[4]}")
    conn.close()

def menu():
    while True:
        print("=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add Student") #name,email,course,age
        print("2. View All Students")
        print("3. Delete Student")
        print("6. Exit")
        print("==================================")
        choice = input("Enter your choice:")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students() 
        elif choice == "3":
            delete_student()
        elif choice == "6":
            break
        else:
            print("Invalid Choice")

menu()