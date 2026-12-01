#Student Management System 
import sqlite3 

def menu():
    while True:
        print("=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add Student") #name,email,course,age
        print("2. View All Students")
        print("6. Exit")
        print("==================================")
        choice = input("Enter your choice:")
        if choice == "1":
            pass
        elif choice == "2":
            pass 
        elif choice == "6":
            break
        else:
            print("Invalid Choice")

menu()