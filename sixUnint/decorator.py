# def my_decorator(func):
#     def wrapper():
#         func()
#         print("assamualaikum")
#         func()
#     return wrapper

# @my_decorator
# def say ():
#     print("...................")

# say()
# say()



def mydesing(design):
    def wrapper():
        design()
        print("Assamualaikum")
        design()
    return wrapper

@mydesing
def desing():
    print("+...............+")

desing()