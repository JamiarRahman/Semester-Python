# def Fibonangki(n):
#     if n <= 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return Fibonangki(n-1) + Fibonangki(n-2)

# def print_series(count):
#     for i in range(count):
#         print(Fibonangki(i), end=", ")


def fibonacci(n):
    a , b = 0, 1
    for i in range(n):
        print(a, end=", ")
        a, b = b, a+b