class QuardramaticEq:
    def __init__(self, a,b,c):
        import math
        d = (b*b)-4*a*c
        if d<0:
            print("Root are Imaginary")
        else:
            x = (-b+math.sqrt(d))/(2*a)
            x2 =(-b-math.sqrt(d))/(2*a)
            print(f"x1 value is {x} \nx2 value is: {x2}")
            print("root are real")
cal = QuardramaticEq(5,5,5)
print(cal)