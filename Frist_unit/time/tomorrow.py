# from datetime import date
# from datetime import timedelta
# today = date.today()
# tomorrow = today+ timedelta(days=1)
# print(f"The date of tomorrow will be {tomorrow}")

from datetime import date
from datetime import timedelta 

today = date.today()
yesterday = today - timedelta(days=1)
yesterday1= yesterday.strftime("%d-%m-%y")
tomorrow = today + timedelta(days=1)
tomorrow1 = tomorrow.strftime("%d/%m/%y")

print(f"yeseterday date: {yesterday1}")
print(f"tomorrow date is : {tomorrow1}")