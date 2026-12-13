print("Students marks analyzer")
details=[("ram",60),("shyam",50),("bibek",69),("suraj",95),("aahana",87)]
result=sorted(details,key=lambda x:x[1],reverse=True)
print(result)

