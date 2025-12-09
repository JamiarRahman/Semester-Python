class Animal:
    def __init__(self, name):
        self.name = name
        print(f"The name of animal is {self.name}")
def sound(self):
    print("meow meow")
class dog(Animal):
    def sound(self):
        print("ka ka ka")
ob = dog("Crow")
ob.sound()