students = []

def add_student(name):
    students.append(name)
    print(name, "added successfully!")

def display_students():
    print("Student List:")
    for student in students:
        print(student)

def delete_student(name):
    if name in students:
        students.remove(name)
        print(name, "deleted successfully!")        

add_student("Amit")
add_student("Priya")
display_students()
