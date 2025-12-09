  

# def one_to_hundred():
#     for i in range(1, 100):
#         if i%2==1:
#             yield i
# for i in one_to_hundred():
#     print(i)

def  on_hundred(num):
    for i in range(1, num+1):
        if i%2==1:
            yield i

num = on_hundred(100)
for  i in num:
    print(i)