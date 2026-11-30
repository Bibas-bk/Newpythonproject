accounta=set()
accountb=set()
n1=int(input("enter a number of followers of account a"))
for name in range(n1):
    name=input("enter a name of followers")
    accounta.add(name)
n2=int(input("enter a number of followers of account b"))
for name in range(n2):
    name=input("enter a name of followers")
    accountb.add(name)

#displaying the followers of both account
print("followers name:",accounta)
print("followers name:",accountb)

#mutual followers
mutual=accounta.intersection(accountb)
print(f"The mutual followers are:{mutual}")

#Unique followers
unique=accounta.union(accountb)
print(f"Unique followers are:{unique}")

#total unique followers
print(f"the total unique followers are:{len(unique)}")
#the followers of account a and b only are:
print(f"the followers of account a only are:{accounta.symmetric_difference(accountb)}")
print(f"the followers of account b only are:{accountb.symmetric_difference(accounta)}")

#checking the followers follow the account
name=input("enter the followers name to check")
if name in accounta:
    print(f"{name } is followers of account a")
else:
    accounta.add(name)
    print("done")

if name in accountb:
    print(f"{name } is followers of account b")
    
else:
    accountb.add(name)
    print("done")

#add and remove followers
select1=input("choose one account(a or b) to follow")
name1=input(f"enter your name to follow account{select1}")
if select1.lower()=='a':
    accounta.add(name1)
    print("done")
elif select1.lower()=='b':
    accountb.add(name1)
    print("done")
else:
    print("invalid account")
#removing
select=input("choose one account(a or b) to remove")
name2=input(f"enter name to remove")
if select.lower()=='a':
    accounta.discard(name2)
    print("done")
elif select.lower()=='b':
    accountb.discard(name2)
    print("done")
else:
    print("invalid selection")