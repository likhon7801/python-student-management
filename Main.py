from student import StudentManager

manager = StudentManager()

manager.add_student("Rahim", 101)
manager.add_student("Karim", 102)

print(manager.get_students())