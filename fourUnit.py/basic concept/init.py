class person:
    def __init__(self, name,age, roll):
        self.name = name
        self.age = age
        self.roll = roll
    def print_info(self):
            print(f"Your name: {self.name} \nYour roll: {self.roll} \nYour Age: {self.age} \n")
ob = person("jamar", 5343, 234)
ob1 = person("alomgir", 5342, 234)
ob.print_info()
ob1.print_info()
