import sys

try:
    a = int(input("Enter the value of a: "))
    b = int(input("Enter the value of b: "))

    print(f"The division result is : {a/b}")

except:
    print(f"The {sys.exc_info()[0]} ocuurred")
else:
    print("Try method working ") #try method kaj korle else method kaj korbe
finally:
    print("Everything is done and end") #sob somai kaj korbe