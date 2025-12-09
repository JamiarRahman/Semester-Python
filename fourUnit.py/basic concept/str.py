class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return(f"My name is {self.name}")

p = Person("Jamiar")
print(p)