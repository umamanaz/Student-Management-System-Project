# management.py

from student import Student

class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self, name, roll_no):
        s = Student(name, roll_no)
        self.students.append(s)
        print(f"{name} added successfully")

    def find_student(self, roll_no):
        for s in self.students:
            if s.roll_no == roll_no:
                return s
        print(f"Student with roll no {roll_no} doesn't exist")
        return None

    def show_all(self):
        if not self.students:
            print("No students available.")
        else:
            for s in self.students:
                s.show_details()


if __name__ == "__main__":
    sm = StudentManagement()

    while True:
        print("\n___ Student Management System ___")
        print("1. Add student")
        print("2. Enroll student")
        print("3. Mark attendance")
        print("4. Show all students")
        print("5. Show attendance")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter student roll no: ")
            sm.add_student(name, roll_no)

        elif choice == "2":
            roll_no = input("Enter student roll no: ")
            student = sm.find_student(roll_no)
            if student:
                course = input("Enter course: ")
                student.enroll(course)

        elif choice == "3":
            roll_no = input("Enter student roll no: ")
            student = sm.find_student(roll_no)
            if student:
                date = input("Enter date (e.g. 2025-10-15): ")
                status = input("Enter status (present/absent): ")
                student.mark_attendance(date, status)

        elif choice == "4":
            sm.show_all()

        elif choice == "5":
            roll_no = input("Enter student roll no: ")
            student = sm.find_student(roll_no)
            if student:
                student.show_attendance()

        elif choice == "6":
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice, try again.")




















