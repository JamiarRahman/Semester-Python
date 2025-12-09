class studenResult:
    def __init__(self, name, gpa):
        self.name = name
        self.__gpa = gpa #private gpa
    def get_gpa(self):
        return self.__gpa
    def set_gpa(self, gpa):
        if 0<= gpa <=5:
            self.__gpa = gpa
        else:
            print("Invalid GPA")

ob = studenResult("mobasser", 5.00)
print(f"name: {ob.name} \n gpa: {ob.get_gpa()}")
ob.set_gpa(3.6)

print(ob.get_gpa())
print(f"name: {ob.name} \n gpa: {ob.get_gpa()}")

ob.name = "lal"
ob.__gpa = 4.3 #akhane private korar jonno kaj kare na
print(f"name: {ob.name} \n gpa: {ob.get_gpa()}")

