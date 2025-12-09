# def added():
#     number = []
#     for i in range(5):
#         num = int(input(f"Enter your {i+1} number: "))
#         number.append(num)
#     total = sum(number)
#     print(f"total result is {total}")
# added()


def added():
    number =[]
    for i in range(5):
        num = int(input(f"Enter your number {1+i}:  "))
        number.append(num)
    total = sum(number)
    print(f'your total result is: {total}')
added()