#regex module in python
import re
text=input("enter some text")
x=re.search("^B.*h$",text,re.IGNORECASE)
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
ram=input("input some string")
y=re.search(r"boy\Z",ram,re.IGNORECASE)
if y:
    print("hello")
