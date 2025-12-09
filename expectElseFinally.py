# x =0
# try:
#     if(x==0):
#         raise ZeroDivisionError
#     print("result is", 1/x)
    
# except ZeroDivisionError:
#     print("please Enter valid input")

# else:
#     print("try or expect is not doing")
# finally:
#     print("Finally is done")


def division ( x, y=10):
    try:
        if x<=0:
            raise ZeroDivisionError
        print(f" divission resutl: {y/x}")
    except ZeroDivisionError:
        print("zerodivission error")
    else:
        print("try or except not working")
    finally:
        print("All done")
division(2)
division(0)