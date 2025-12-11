# In CRUD file i write functions of meanu such as add new student and etc.........

from data import students, faculty, courses, student_courses


def AddNewStudent():
    print("\nAdd New Student")

    full_name = input("Enter Full Name: ").strip()
    if full_name == "":
        print("Full Name cannot be empty!")
        return

    department = input("Enter Department: ").strip()
    if department == "":
        print("Department cannot be empty!")
        return

    semester = input("Enter Semester: ").strip()
    if semester == "":
        print("Semester cannot be empty!")
        return

    contact = input("Enter Contact Number: ").strip()
    if contact == "":
        print("Contact Number cannot be empty!")
        return

    if not contact.isdigit():
        print("Contact Number must contain only numbers!")
        return

    student_id = str(len(students) + 1 )

    students[student_id] = {
        "name": full_name,
        "department": department,
        "semester": semester,
        "contact": contact,
    }
    student_courses[student_id] = []
    
    with open("students.txt", "a") as f:
        f.write(f"{student_id},{full_name},{department},{semester},{contact}\n")

    print(f"Student added successfully! Assigned Student ID: {student_id}")


def AddNewFacultyMember():
    name = input("Enter Faculty Name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    if name in faculty:
        print("Faculty member already exists!")
        return
    faculty.append(name)
    print(f"Faculty member '{name}' added successfully!")


def RegisterNewCourse():
    print("\nRegister New Course")

    course_name = input("Enter Course Name: ").strip()
    if course_name == "":
        print("Course name cannot be empty!")
        return

    credit_hours = input("Enter Credit Hours: ").strip()
    if credit_hours == "" or not credit_hours.isdigit():
        print("Credit Hours must be numbers and cannot be empty!")
        return

    department = input("Enter Department: ").strip()
    if department == "":
        print("Department cannot be empty!")
        return

    course_code = str(len(courses) + 1)

    courses[course_code] = {
        "name": course_name,
        "credit_hours": credit_hours,
        "department": department,
    }

    with open("courses.txt", "a") as f:
        f.write(f"{course_code},{course_name},{credit_hours},{department}\n")

    print(f"Course registered successfully! Assigned Course Code: {course_code}")


def AssignCoursetoStudent():
    print("\nAssign Course to Student")

    if not students:
        print("No students available!")
        return
    if not courses:
        print("No courses available!")
        return

    print("\nStudents:")
    for sid, info in students.items():
        print(f"ID: {sid}, Name: {info['name']}")

    student_id = input("Enter Student ID: ").strip()
    if student_id not in students:
        print("Student ID not found!")
        return

    print("\nCourses:")
    for code, info in courses.items():
        print(f"Code: {code}, Name: {info['name']}")

    course_code = input("Enter Course Code: ").strip()
    if course_code not in courses:
        print("Course code not found!")
        return

    if course_code in student_courses[student_id]:
        print(f"Student already enrolled in '{courses[course_code]['name']}'!")
        return

    student_courses[student_id].append(course_code)

    with open("enrollments.txt", "a") as f:
        f.write(f"{student_id},{course_code}\n")

    print(
        f"Course '{courses[course_code]['name']}' assigned to student '{students[student_id]['name']}' successfully!"
    )


def ViewAllStudents():
    print("\nAll Students:")
    if not students:
        print("No students found!")
        return
    for sid, info in students.items():
        print(
            f"ID: {sid}, Name: {info['name']}, Dept: {info['department']}, Semester: {info['semester']}, Contact: {info['contact']}"
        )


def ViewAllCourses():
    print("\nAll Courses:")
    if not courses:
        print("No courses found!")
        return
    for code, info in courses.items():
        print(
            f"Code: {code}, Name: {info['name']}, Credits: {info['credit_hours']}, Dept: {info['department']}"
        )


def GenerateStudentReport():
    student_id = input("Enter Student ID: ").strip()

    if student_id not in students:
        print("Student not found!")
        return

    student_info = students[student_id]
    assigned_courses = student_courses.get(student_id, [])

    print(f"\nReport for {student_info['name']}")
    print(f"Student ID: {student_id}")
    print(f"Department: {student_info['department']}")
    print(f"Semester: {student_info['semester']}")
    print(f"Contact: {student_info['contact']}")

    if not assigned_courses:
        print("No courses assigned.")
        total = 0
    else:
        print("\nEnrolled Courses:")
        for code in assigned_courses:
            course_info = courses.get(code)
            if course_info:
                print(
                    f"{code} - {course_info['name']} ({course_info['credit_hours']} credits, Dept: {course_info['department']})"
                )
        total = len(assigned_courses)

    print(f"\nTotal Courses Enrolled: {total}")
