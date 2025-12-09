def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
n = int(input("Enter your value: "))
if n<0:
    print("Negative Number is not allowed")
else:
    print(f"The factorial of {n} is {factorial(n)}")


