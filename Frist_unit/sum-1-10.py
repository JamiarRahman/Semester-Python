def sum():
    n = 0
    for i in range(101):
        if i%2==1:
            continue
        print(i)
        n = i+n
    print(n)
sum()