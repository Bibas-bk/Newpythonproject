x="&this is one string method"
print(x.capitalize())
print(x.casefold())
print(x.center(20))
print(x.count("is"))
print(x.encode())
print(x.endswith("d"))
print(x.expandtabs(9))
print(x.find("one"))
print("hello world",format(x))

dict={
    "name":"bibas",
    "age":23
}
print("my name is {name} and i am {age} years old".format_map(dict))
print(x.index("is"))
print(x.isalnum())
print(x.isalpha())
print(x.isascii())
print(x.isdecimal())
print(x.isdigit())
list=["ram","shyam"]
print("*".join(list))
print(x.ljust(22))
print(x.rjust(10))

print(x.lstrip("&"))
table=str.maketrans("o","z")
result=x.translate(table)
print(result)
print(x.swapcase())
y="24"
print(y.zfill(5))#it is used to fill to given length using this zeroes