class Student:
    def __init__(self, name, gpa):
        self.name = name
        self.__gpa = gpa   # private variable

    def set_gpa(self, gpa):
        if 0 <= gpa <= 5:
            self.__gpa = gpa
        else:
            print("Invalid GPA!")

    def get_gpa(self):
        return self.__gpa


# 🔹 ব্যবহার
s1 = Student("Mobasser", 4.5)

print("Name:", s1.name)             # ✅ Access allowed
print("GPA:", s1.get_gpa())         # ✅ Access through method

s1.set_gpa(3.8)                     # ✅ Valid GPA set
print("Updated GPA:", s1.get_gpa())

s1.set_gpa(6.0)                  

s1.__gpa = 0.0                      # ❌ এইটা private, কাজ করবে না
print("After invalid direct change attempt:", s1.get_gpa())
