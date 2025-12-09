def one_to_hundred():
    for i in range(1, 101):
        yield i

# জেনারেটর কল করে ব্যবহার
for num in one_to_hundred():
    print(num)
