class animal:
    def print_info(self):
        print('Iam a Animal')
class Person:
    def print_info(self):
        print("Iam a Person")
def show_info(obj):
    obj.print_info()
        
a = animal()
p = Person()
show_info(a)


