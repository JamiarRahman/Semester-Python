from datetime import date
from datetime import timedelta
today = date.today()
print(today.strftime(" %d-%m-%y"))

yesterday = today - timedelta(days=1)
print(f"the date of  yesterday: {yesterday}")
tomorrow = today+timedelta(days=1)
print(f"The date of tomorrow will be {tomorrow}")