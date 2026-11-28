from student import StudentManager

manager = StudentManager()

manager.add_student("Rahim", 101)
manager.add_student("Karim", 102)
result = manager.search_student(101)

if result:
    print("Student Found:", result)
else:
    print("Student Not Found")

print(manager.get_students())