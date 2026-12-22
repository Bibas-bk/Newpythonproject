txt=f"The price of watch ii $95"
print(txt)
#placeholder and modifiers
price=int(input("enter a price of given items"))
quantity=int(input("enter a quantity of items"))
print(f"TOtal:The price of these items is {price*quantity}")

#conversation between customers and shopkeeper
print("customer says: 'what is a price of this sweater")
price=float(input("Enter a price of sweater"))
print(f"shopkeeper says: 'the price is {price}")
print(f"customer says:{'expensive' if price>2000 else 'Normal'}")
print("customer says: can you give me some discount")
discount=int(input("enter a discount"))
print(f"shopkeeper says: i can give{discount}% discount")
print(f"so final price is {price-(price*discount/100)}")

#converting feet into meters
def conversion(feet):
    return feet*0.3048
feet1=int(input("enter a feet of plane flying"))
txt=f"The plane is flying at a {conversion(feet1)} meter altitude"
print(txt)
#left align the value
print(f"ram is good boy {1:<8} and smart")
#center align
print(f"ram is good boy {1:^8} and smart")
#adding + and - at left most position
print(f"ram is good boy {-1:=8} and smart")
print(f"ram is good boy {5:b} and smart")
#use of format
quantity = 3
itemno = 567
price = 49
myorder = "I want {} pieces of item number {} for {:.2f} dollars."
print(myorder.format(quantity, itemno, price))
#using a index
quantity = 3
itemno = 567
price = 49
myorder = "I want {0} pieces of item number {1} for {2:.2f} dollars."
print(myorder.format(quantity, itemno, price))

