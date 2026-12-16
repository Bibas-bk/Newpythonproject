import datetime
x=datetime.datetime.now()
print(x)
print(x.year)
print(x.strftime("%A"))
#creating  date objects
x=datetime.datetime(2020,5,17)
print(x)
#strftime() is a method for formatted date and objects into readable string
print(x.strftime("%B"))#month name full version
print(x.strftime("%a"))
print("today gaete:",x.strftime("%d"))
print("microsecond",x.strftime("%f"))
print("tIME ZONE:",x.strftime("%Z"))