students = []

def add_student(name):
    students.append(name)
    print(name, "added successfully!")

def display_students():
    print("Student List:")
    for student in students:
        print(student)

add_student("Amit")
add_student("Priya")
display_students()