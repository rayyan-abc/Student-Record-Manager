from student_manager import StudentManager
sm = StudentManager()
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter Choice: ")
    if choice == "1":
        sm.add_student()
    elif choice == "2":
        sm.view_students()
    elif choice == "3":
        sm.search_student()
    elif choice == "4":
        sm.update_student()
    elif choice == "5":
        sm.delete_student()
    elif choice == "6":
        sm.generate_report()
        print("Good Bye")
        break
    else:
        print("Invalid Choice")