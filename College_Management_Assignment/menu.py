# This file shows the menu after login or register

from CRUD import (
    AddNewStudent,
    AddNewFacultyMember,
    RegisterNewCourse,
    AssignCoursetoStudent,
    ViewAllCourses,
    GenerateStudentReport,
    ViewAllStudents,
)


def menu():
    while True:
        print("\n1. Add New Student")
        print("2. Add New Faculty Member")
        print("3. Register New Course ")
        print("4. Assign Course to Student")
        print("5. View All Students")
        print("6. View All Courses")
        print("7. Generate Student Report")
        print("8. Logout / Exit System")
        choice = input("Choose an option: ")

        if choice == "1":
            AddNewStudent()
        elif choice == "2":
            AddNewFacultyMember()
        elif choice == "3":
            RegisterNewCourse()
        elif choice == "4":
            AssignCoursetoStudent()
        elif choice == "5":
            ViewAllStudents()
        elif choice == "6":
            ViewAllCourses()
        elif choice == "7":
            GenerateStudentReport()
        elif choice == "8":
            break
        else:
            print("Invalid choice!")
