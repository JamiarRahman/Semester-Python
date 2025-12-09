# Base class
class SchoolMember:
    def show_info(self):
        pass  # Base class এ শুধু method define করা

# Student subclass
class Student(SchoolMember):
    def __init__(self, name, roll, class_name):
        self.name = name
        self.roll = roll
        self.class_name = class_name

    def show_info(self):
        print("Student Info:")
        print(f"Name: {self.name}")
        print(f"Roll: {self.roll}")
        print(f"Class: {self.class_name}\n")

# Teacher subclass
class Teacher(SchoolMember):
    def __init__(self, name, subject, experience):
        self.name = name
        self.subject = subject
        self.experience = experience

    def show_info(self):
        print("Teacher Info:")
        print(f"Name: {self.name}")
        print(f"Subject: {self.subject}")
        print(f"Experience: {self.experience} years\n")

# Polymorphic function
def display_member_info(member):
    member.show_info()

# Create objects
student1 = Student("Jamiar", 102, "10")
teacher1 = Teacher("Mobasser", "Math", 5)

# Use polymorphism
display_member_info(student1)
display_member_info(teacher1)
