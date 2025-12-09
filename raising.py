a = int(input("Enter your number: "))
b = int(input("Enter your number: "))

try:
    if a<0 or b<0:
        raise ZeroDivisionError
    print(a/b)
except ZeroDivisionError:
    print("Enter your valid input")