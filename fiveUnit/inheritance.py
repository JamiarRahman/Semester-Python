class Calculation:
    def addition(self,x,y):
        return x+y
    def substract(self, x, y):
        return x-y
    def multiplication(self, x,y):
        return x*y
    def division(self,x,y):
        try:
            return x/y
        except ZeroDivisionError:
            return ('zero division error')
class SubCalculation(Calculation):
    def square(sefl, x):
        return x*x
    def cube(self,x):
        return x*x*x
my_calculation = SubCalculation()
print(my_calculation.addition(5,7))
print(my_calculation.substract(10,4))
print(my_calculation.multiplication(10,3))
print(my_calculation.cube(5))
print(my_calculation.square(5))
print(my_calculation.division(4,2))
