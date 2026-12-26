
# Question 2: School
# In this exercise, we create a School class.
# The class stores school information, students and teachers.
# We use a list for students and a dictionary for teachers.


class School:

    # Initialize the school name and foundation year.
    # Create an empty list for students.
    # Create an empty dictionary for teachers.
    def __init__(self, name, foundation_year):
        self.name = name
        self.foundation_year = foundation_year
        self.students = []
        self.teachers = {}

    # Add a new student to the students list.
    # Each student has a name and a class.
    def add_new_student(self, student_name, class_name):
        student = {
            "name": student_name,
            "class": class_name
        }

        # append() adds a new item to the list.
        self.students.append(student)

    # Add a new teacher to the teachers dictionary.
    # The teacher's name is the key.
    # The teacher's branch is the value.
    def add_new_teacher(self, teacher_name, branch):
        self.teachers[teacher_name] = branch

    # Display all students and their classes.
    def view_student_list(self):
        print("Student List:")

        # Loop through the students list.
        for student in self.students:
            print(student["name"], "-", student["class"])

    # Display all teachers and their branches.
    def view_teacher_list(self):
        print("Teacher List:")

        # items() returns dictionary keys and values.
        for name, branch in self.teachers.items():
            print(name, "-", branch)


# Create a School object.
school = School("Green School", 1995)

# Add students to the school.
school.add_new_student("Ali", "5A")
school.add_new_student("Ayse", "6B")

# Add teachers to the school.
school.add_new_teacher("Mehmet", "Mathematics")
school.add_new_teacher("Zeynep", "Science")

# Display school information.
print("School:", school.name)
print("Foundation Year:", school.foundation_year)

# Display student and teacher lists.
school.view_student_list()
school.view_teacher_list()


# Expected output:
# School: Green School
# Foundation Year: 1995
# Student List:
# Ali - 5A
# Ayse - 6B
# Teacher List:
# Mehmet - Mathematics
# Zeynep - Science
