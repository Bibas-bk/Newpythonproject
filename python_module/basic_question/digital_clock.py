import datetime
import time
print("Digital clock")
date1=datetime.datetime.now()
print("current date and time",date1)
print("Year:",date1.year)
print("Month:",date1.month)
print("day:",date1.day)
print("formatted:",date1.strftime("%d-%m-%Y"))
print("current-time:",time.ctime())
