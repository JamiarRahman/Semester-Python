class TriangleArea:
    def __init__(self,a, b ,c):
        import math
        if (a+b)>c and (b+c)>a and (c+a)>b:
            s = (a+b+c)/2*a
            area = math.sqrt(s*(s-a)*(s-b)*(s-c))
            print(f"The triangel Ares is: {area}")
        else:
            print("Triangle not possible")

ob =TriangleArea(2,7,8)