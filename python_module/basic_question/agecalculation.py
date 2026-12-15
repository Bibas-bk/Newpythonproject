import datetime
print("Calculate your age")
year=int(input("enter your date of birth year "))
month=int(input("enter your date of birth month"))
day=int(input("enter your date of birth day"))
dob=datetime.date(year,month,day)
current=datetime.date.today()

age=current.year-dob.year
print(f"You are {age} years old")