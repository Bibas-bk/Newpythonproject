#regex module in python
import re
text=input("enter some text")
x=re.search("^B.*h$",text)
if x:
    print("it starts with B and end with h")
else:
    print("not satisfy regx condition")

y=re.findall(r"\d+",text)
print(y)

z=re.split(r"\s",text)
print(z)

m=re.sub(r"\d","*",text)
print(m)
