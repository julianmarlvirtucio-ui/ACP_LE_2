# Step 1: Create a Student Class
class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses=None):
        self.id_name = (student_id, student_name)  # Tuple
        self.email = email                         # String
        self.grades = grades if grades else {}     # Dictionary {subject: score}
        self.courses = courses if courses else set()  # Set of enrolled courses

    def __str__(self):
        return (f"ID: {self.id_name[0]}, Name: {self.id_name[1]}, Email: {self.email}, "
                f"Grades: {self.grades}, Courses: {list(self.courses)}")

# Step 2: Create a StudentRecords Class
class StudentRecords:
    def __init__(self):
        self.students = []  # List to store student objects

    # Step 3: Add a Student
    def add_student(self, student_id, student_name, email, grades=None, courses=None):
        student = Student(student_id, student_name, email, grades, courses)
        self.students.append(student)
        return "Student added successfully"

    # Step 4: Update a Student
    def update_student(self, student_id, email=None, grades=None, courses=None):
        for student in self.students:
            if student.id_name[0] == student_id:
                if email:
                    student.email = email
                if grades:
                    student.grades.update(grades)
                if courses:
                    student.courses.update(courses)
                return "Student updated successfully"
        return "Student not found"

    # Step 5: Delete a Student
    def delete_student(self, student_id):
        for student in self.students:
            if student.id_name[0] == student_id:
                self.students.remove(student)
                return "Student deleted successfully"
        return "Student not found"

    # Step 6: Enroll in a Course
    def enroll_course(self, student_id, course):
        for student in self.students:
            if student.id_name[0] == student_id:
                student.courses.add(course)
                return "Course added successfully"
        return "Student not found"

    # Step 7: Search Student by ID
    def search_student(self, student_id):
        for student in self.students:
            if student.id_name[0] == student_id:
                return str(student)
        return "Student not found"

# Example usage (for testing)
if __name__ == "__main__":
    records = StudentRecords()

    print(records.add_student("S001", "Julian", "julian@gmail.com"))
    print(records.add_student("S002", "Nathan", "Nathan@gmail.com", {"IT121": 85}, {"OOP"}))
    
    print(records.search_student("S001"))
    print(records.update_student("S001", grades={"MATH": 90}))
    print(records.enroll_course("S001", "IT121"))
    print(records.search_student("S001"))
    
    print(records.delete_student("S002"))
    print(records.search_student("S002")) 
