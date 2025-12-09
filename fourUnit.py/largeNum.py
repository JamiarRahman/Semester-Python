class LargeNumber:
    def __init__(self,a ,b,c):
        if (a>b) and a>c:
            print(f'large number is : {a}')
        elif b>a and b>c:
            print(f'lange number is: {b}')
        else:
            print(f"large number is : {c}")

cal = LargeNumber(70,30,50)