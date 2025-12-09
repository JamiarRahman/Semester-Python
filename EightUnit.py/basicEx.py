# import logging
# def divide(x, y):
#     try:
#         result = x / y
#         logging.info(f"Divide successful: {x}/{y} = {result}")
#         return result
#     except ZeroDivisionError:
#         logging.error("Division by zero error")

# divide(10,2)


import logging

# Logging configuration
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def divide(x, y): 
    try:
        result = x / y
        logging.info(f"Divide successful: {x}/{y} = {result}")
       
    except ZeroDivisionError:
        logging.error("Division by zero error")

divide(10, 2)
divide(5, 0)


