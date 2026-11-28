#student result mangement
records=(("hari",1,45,67,85),("bibas",2,34,65,76),("gita",3,56,67,86),("sudarshan",4,78,67,89))
for x in records:
    (name,roll,english,math,computer)=x
    total=english+math+computer
    per=round(total/300*100)
    print(f"{name} obtained total:{total} marks and percentage : {per}%")


#Cricket Scoreboard
playerrecord=(("sachin",67,45,4,5),("Dhoni",34,30,3,1),("virat",20,18,3,0))
totalruns=0
highest=playerrecord[0]

for x in playerrecord:
    (playername,runs,ballsfaced,fours,sixes)=x
    totalruns+=runs
    if runs>highest[1]:
        highest=x

    
print(f"Total runs:{totalruns}")
print(f"highest scorer is {highest[0]} and he score{highest[1]}")

#library mangement system
book1=[]
n = int(input("Enter number of books: "))

for x in range(n):
    bookid=int(input("enter a book id"))
    BookName=input("enter a name of book")
    Author=input("enter a author name of book")
    price=float(input("enter a price of book"))
    status=input("enter a status of book")
    book=(bookid,BookName,Author,price,status)
    book1.append(book)
book1=tuple(book1)
for x in book1:
    print(x)
search=int(input("enter a id of book id to search"))    
for x in book1:
    (bookid,name,author,price,status)=x
    if search== x[0]:
        print("book is available")

   
