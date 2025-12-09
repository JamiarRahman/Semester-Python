import re
name = "jamiar 43, babu 12"
pattern = r"\d+"
str = re.findall(pattern, name)
print(str)

for i in str:
    print(int(i))
    print(type(i))