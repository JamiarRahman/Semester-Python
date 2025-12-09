import sys
random_list =['a', 0,21]

for entry in random_list:
    try:
        print("The input: ", entry)
        r=1/int(entry)
        break
    except:
        print("Oops!", sys.exc_info()[0])
print("resutl: ", r)
