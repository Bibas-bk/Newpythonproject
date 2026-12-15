import datetime
print("Calculate your age")
date=int(input("enter your date of birth "))
#dob=datetime.date(year,month,day)
current=datetime.date.today()
cyear=current.year
cmonth=current.month
age=cyear-date
print(f"You are {age} years old")