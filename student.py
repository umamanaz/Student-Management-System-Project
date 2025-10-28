# student.py

class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.courses = []
        self.attendance = {}

    def enroll(self, course):
        self.courses.append(course)
        print(f"{self.name} enrolled in {course}")

    def mark_attendance(self, date, status):
        self.attendance[date] = status
        print(f"Attendance marked for {self.name}: {status}")

    def show_details(self):
        print(f"\nName: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Courses: {', '.join(self.courses) if self.courses else 'None'}")

    def show_attendance(self):
        print(f"\nAttendance record for {self.name}:")
        if not self.attendance:
            print("No attendance recorded")
        else:
            for date, status in self.attendance.items():
                print(f"{date}: {status}")

