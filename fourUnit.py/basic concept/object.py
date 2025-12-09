class personObject:
    def __init__(self,name, roll , gpa):
        self.name = name
        self.roll = roll
        self.gpa = gpa
    def Print_info(self):
        print(f'Your name: {self.name} \nYour Roll: {self.roll} \nYour GPA: {self.gpa} \n')

object1 = personObject("mobasser", 807204, 20)
object2 = personObject("Jamiar", 808393, 21)
object3 = personObject("Alomgir", 809226, 19)

object1.Print_info()
object2.Print_info()
object3.Print_info()