def division(a,b):
    try:
        print(f"The division result is : {a/b} ")
    except ZeroDivisionError:
        print("Zero division error is \n")

    else:
        print("Try function is working")

division(10,0)
division(10,2)