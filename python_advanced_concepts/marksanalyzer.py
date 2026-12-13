print("Students marks analyzer")
details=[("ram",60),("shyam",50),("bibek",69),("suraj",95),("aahana",87)]
result=sorted(details,key=lambda x:x[1],reverse=True)
print(result)
print("total marks")
def total(students):
    if len(students)==0:
        return 0
    else:
        return students[0][1]+total(students[1:])
total1=total(details)
print("total marks of students is:",total1)
for x,y in details:
    if y>=45:
        print(f"{x} is passed")
    else:
         print(f"{x} is failed")