mytuple=(1,2,3,4,5)
print(mytuple)
#tuple without parenthesis
tuplw="ram","shyam","hari"
print(tuplw)
print(type(tuplw))
tup=("shiva","hari","pandey","safal")
print(len(tup))
tup1=("krishna")
print(type(tup1))
#empty tuple
thistupe=()
print(type(thistupe))
#string ,int and boolean dattypes in python tuples
tuple1=("ram","sita","laxman","hanuman")
tuple2=(1,2,3,4,5)
tuple3=(True,False,False)
#tuple constructor in double rounded bracket
tup=tuple(("ram","shyam","hari","john"))
print(tup)
#method to access to tuple of items
thistuple=("apple","ram","cherry")
print(f"accessing the first element of tuple{thistuple[0]}")
#negative -1 refers to last item and -2 refers to second last items
print(thistuple[2:3])
print(thistuple[-1:-2])
if "ram" in tup:
    print("ram is in a tuple")

tuple3=("apple","banana","cherry")
y=list(tuple3)
y.remove("apple")
y.append("mango")

thistuple=tuple(y)
print(thistuple)
tuple5=("apple","banana","cherry")
y=("orange",)
tuple5+=y
del tuple5
number=(12,24,45)
(rM,dds,bina)=number
print(rM)
print(dds)
print(bina)
cast=("kami","dami","sarki","bahun")
(ram,*hari,shaym)=cast
print(ram)
print(hari)
print(shaym)

"""Question 2: Shopping Cart

A customer purchases five products.
products = ("Laptop", "Mouse", "Keyboard", "Monitor", "Printer")



Perform the following tasks:
- Print the first product.
- Print the last product.
- Print products from index 1 to 3.
- Check whether "Mouse" exists in the tuple.
- Find the total number of products."""
print("A customer purchase the following products")
products = ("Laptop", "Mouse", "Keyboard", "Monitor", "Printer")
print(f"first product is {products[0]}")
print(f"Last product is {products[-1]}")
print(f"the three product is {products[1:3]}")
if "Mouse" in products:
    print("Mouse exists in tuple ")
print(f"the total number of product is {len(products)}")