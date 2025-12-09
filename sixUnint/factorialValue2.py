class Factorial:
    def __init__(self, n):
        self.n = n
        self.current = 1
        self.resutl = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.current > self.n:
            raise StopIteration
        self.resutl *=self.current
        self.current +=1
        return self.resutl
    
fact = Factorial(5)
for val in fact:
    pass
print(val)
        