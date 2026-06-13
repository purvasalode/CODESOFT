import json

# Student Class
class Student:
    def __init__(self, roll_no, name, grade):
        self.roll_no = roll_no
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "grade": self.grade
        }


# Student Management System Class
class StudentManagementSystem:
    def __init__(self):
        self.students = []
        self.load_data()

    # Add Student
    def add_student(self):
        roll_no = input("Enter Roll Number: ").strip()

        if not roll_no:
            print("Roll Number cannot be empty!")
            return

        for student in self.students:
            if student.roll_no == roll_no:
                print("Roll Number already exists!")
                return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        grade = input("Enter Grade: ").strip()

        student = Student(roll_no, name, grade)
        self.students.append(student)

        print("Student added successfully!")
        self.save_data()

    # Remove Student
    def remove_student(self):
        roll_no = input("Enter Roll Number to remove: ")

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student removed successfully!")
                self.save_data()
                return

        print("Student not found!")

    # Search Student
    def search_student(self):
        roll_no = input("Enter Roll Number to search: ")

        for student in self.students:
            if student.roll_no == roll_no:
                print("\nStudent Found")
                print("Roll No:", student.roll_no)
                print("Name:", student.name)
                print("Grade:", student.grade)
                return

        print("Student not found!")

    # Edit Student
    def edit_student(self):
        roll_no = input("Enter Roll Number to edit: ")

        for student in self.students:
            if student.roll_no == roll_no:
                student.name = input("Enter New Name: ")
                student.grade = input("Enter New Grade: ")

                print("Student record updated!")
                self.save_data()
                return

        print("Student not found!")

    # Display All Students
    def display_students(self):
        if len(self.students) == 0:
            print("No student records available.")
            return

        print("\n----- Student Records -----")

        for student in self.students:
            print(f"Roll No: {student.roll_no}")
            print(f"Name: {student.name}")
            print(f"Grade: {student.grade}")
            print("-" * 25)

    # Save Data to File
    def save_data(self):
        data = [student.to_dict() for student in self.students]

        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)

    # Load Data from File
    def load_data(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)

                for item in data:
                    self.students.append(
                        Student(
                            item["roll_no"],
                            item["name"],
                            item["grade"]
                        )
                    )

        except FileNotFoundError:
            pass

    # Menu
    def menu(self):
        while True:
            print("\n===== STUDENT MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. Remove Student")
            print("3. Search Student")
            print("4. Edit Student")
            print("5. Display All Students")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.remove_student()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.edit_student()

            elif choice == "5":
                self.display_students()

            elif choice == "6":
                print("Exiting Student Management System...")
                break

            else:
                print("Invalid choice! Please try again.")


# Main Program
sms = StudentManagementSystem()
sms.menu()