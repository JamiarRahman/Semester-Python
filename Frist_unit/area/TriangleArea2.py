# import math
# def TriangleArea():
#     a = float(input('Enter your value of a: '))
#     b = float(input('Enter your value of b: '))
#     c = float(input('Enter your value of c: '))
#     if a+b>c and b+c>a and c+a>b:
#         s =(a+b+c)/2
#         area = math.sqrt(s*(s-a)*(s-b)*(s-c))
#         print(f"The Triangle Area is {area}")
#     else:
#         print("triangle is not possible")
# TriangleArea()


import math
def triangleArea():
    a = int(input("Enter your value of a: "))
    b = int(input("Enter your value of b: "))
    c = int(input("Enter your value of c: "))
    if a+b>c and b+c>a and c+a>b:
        s = (a+b+c)/2
        area = math.sqrt(s*(s-a)*(s-b)*(s-c))
        print(f"triangle area is: {area}")
    else:
        print("Triangle not possible")

triangleArea()
