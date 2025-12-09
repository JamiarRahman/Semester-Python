from datetime import date
from datetime import timedelta

def yesterday():
    today = date.today()
    yesterday = today-timedelta(days=1)
    return yesterday
print(f"the date of yesterday is {yesterday()}")