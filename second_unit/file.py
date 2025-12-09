def myfile():
    text = open("MyFile.txt", "w")
    line1 = input("Enter your first line: ")
    line2 = input("Enter your second line: ")
    line3 = input("Enter your third line: ")
    text.write("\n")
    text.write(line1); text.write("\n")
    text.write(line2); text.write("\n")
    text.write(line3); text.write("\n")
    text.close()
myfile()

read_text = open("MyFile.txt", "r")
print(read_text.read())
read_text.close()


# def file ():
#     text = open("mytext.txt", "w")
#     a = input("Enter your text name: ")
#     b = input("Enter your text name: ")
#     c = input("Enter your text name: ")
#     text.write("\n")
#     text.write(a); text.write("\n")
#     text.write(b); text.write("\n")
#     text.write(c); text.write("\n")
#     text.close()
# file()