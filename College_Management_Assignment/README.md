Assignment: College Management System (CLI-Based) 
With Login & Password Authentication 
Scenario: 
You are hired as a Python developer to design a Command-Line Based College 
Management System (CMS) for a college that wants a simple, secure, non-GUI 
application. The system will be used by administrators and faculty members to manage 
students, courses, and basic operations. 


SYSTEM REQUIREMENTS 
1. Login and Authentication Module
 - System starts with secure login.
 - Credentials stored in users.txt 
 - User enters username/password (password hidden using getpass) 
 - 3 incorrect attempts → Access denied. 


2. Main Menu After Login: 
1. Add New Student 
2. Add New Faculty Member 
3. Register New Course 
4. Assign Course to Student 
5. View All Students 
6. View All Courses 
7. Generate Student Report 
8. Logout / Exit System 


3. Student Management 
- Add new student with: 
Student ID (auto-generated) 
Full Name 
Department 
Semester 
Contact Number - Save in students.txt 


4. Course Management 
- Add new course with: 
Course Code (auto-generated) 
Course Name 
Credit Hours 
Department - Save in courses.txt 


5. Student
-Course Assignment 
- Assign courses to student 
- Validate student ID & course code 
- Save mapping in enrollments.txt 
- Prevent duplicate enrollments 


6. Reporting Module 
- Input: Student ID 
- Output: Student details, enrolled courses, total courses 
- Error if student not found 
FILE REQUIREMENTS: 
users.txt, students.txt, courses.txt, enrollments.txt 
PROGRAM REQUIREMENTS: 


Use functions: 

login(), add_student(), add_course(), add_faculty(), assign_course(), generate_report(), 
save_to_file(), load_from_file() 

Input Validation: 
- Empty input 
- Non-numeric values 
- Invalid IDs or course codes 
Error Handling: 
- try/except for file errors, value errors 

<!-- 
FINAL TASKS: 
A. Explanation of system logic 
B. Flowchart of system 
C. Complete Python Program 
D. Sample Output 
-->