class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self, name, student_id):
        student = {
            "name": name,
            "id": student_id
        }

        self.students.append(student)

    def get_students(self):
        return self.students
    def search_student(self, student_id):
        for student in self.students:
          if student["id"] == student_id:
            return student

        return None