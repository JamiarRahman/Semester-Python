def divide(x,y):
    try:
        r=x/y
    except ZeroDivisionError:
        print("zero are not divided any number")
    else:
        print("your division resutl is: ",r)

divide(10,2)
divide(10,0)