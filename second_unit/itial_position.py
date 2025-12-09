def Myfile():
    f = open("MyFile.txt", "r")
    print(f.tell())
    print(f.seek(4,0))
    print(f.read(5))
    print(f.tell())
    print(f.read(10))
    f.close()
Myfile()

