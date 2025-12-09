import sys
numbers = ["a",0,2]
for i in numbers:
    try:
        print(f'The entry number is: {i}')
        print(f"division result is: {1/int(i)} \n")
    except:
        print(f"OOp! {sys.exc_info()[0]} is occurred \n")

#sys.exc_info tupple return kore sekhan theke frist value neoyar jonno [0] use kora hoi