# def test_prime(n):
#     if n==1:
#         return 0
        
#     elif n==2:
#         return 1
#     else:
#         for i in range(2, n+1):
#             if n%i==0:
#                 return 0
  
# n = int(input("enter your value: "))
# if test_prime(n)==0:
#     print("prime number")
# else:
#     print("not prime")


def primeNum(n):
    if n<=1:
        return 0
    elif n==2:
        return 1
    else:
        for i in range(2, int(n**0.5)+1):
            if n%i==0:
                return 0
        return 1
n = int(input("Enter your Value: "))
if primeNum(n) ==1:
    print("Prime number")
else:
    print("not prime")