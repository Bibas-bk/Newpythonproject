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