thislist=["ram","shyam","hari","sushil","jeevan"]
newlist=thislist.copy()
print(newlist)
#alternative way to copy the list
newlist2=list(thislist)
#copy the list using slice operator 
numbers=[1,2,3,4,5,6]
mylist=numbers[:]

print(mylist)

cart = ["Laptop", "Mouse", "Keyboard"]
customer_cart=cart.copy()
print(customer_cart)