class driver:
    def drive(self):
        pass
class carDriver(driver):
    def drive(self):
        print("Driving Car")
class trunkDriver(driver):
    def drive(self):
        print("Trunk Driving")
c = carDriver()
c.drive()

t = trunkDriver()
t.drive()


# class student:
#     def lerning(self):
#         pass
# class chemistry(student):
#     def lerning(self):
#         print("chemistry learning")
# class python(student):
#     def lerning(self):
#         print("python lerning")



