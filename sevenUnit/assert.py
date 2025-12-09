def Square():
    try:
        a = int(input("Enter you positive Value: "))
        assert a>=0, "only possitive number is allowed"
    except AssertionError as e:
        print(f"Assertion Error: {e}")
    else:
        print(f"The square value of {a} is {a*a}")

Square()

# def square_positive_number():
#     try:
#         x = int(input("Enter a positive number: "))
#         assert x > 0, "Only positive numbers are allowed"
#     except AssertionError as e:
#         print(f"AssertionError occurred: {e}")
#     except ValueError:
#         print("ValueError occurred: Please enter a valid number")
#     else:
#         print(f"The square of {x} is {x * x}")

# # ফাংশন কল
# square_positive_number()
