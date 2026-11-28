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