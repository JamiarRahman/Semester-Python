def square(a):
    assert a>=0, "only assert massage"
    print(a*a)
try:
    square(10)
except AssertionError as msg:
    print(msg)