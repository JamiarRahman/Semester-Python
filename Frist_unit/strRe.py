# def str_revese(str):
#     string1 = ""
#     index = len(str)
#     while index > 0:
#         string1 = string1 + str[index-1]
#         index = index-1
#     return string1

# entry = input("Enter your string: ")

# result = str_revese(entry)
# print(f"Your revese string is : {result}")


def strre(str):
    str1 = ""
    index = len(str)

    while index>0:
        str1 = str1+str[index-1]
        index =index-1
    return str1
n = input("enter  yoour value: ")
print(f"your revesrse str: {strre(n)}")





