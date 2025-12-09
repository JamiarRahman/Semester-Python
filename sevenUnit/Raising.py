a = int(input("Enter your value: "))
b = int(input("Enter your value: "))

try:
    if a<0 and b<0:
        raise ZeroDivisionError
    print(f"division result: {a/b}")
except ZeroDivisionError:
    print("not possible divided zero")
