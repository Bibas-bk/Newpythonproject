number=(5, 2, 8, 5, 3, 1, 7, 2, 9, 5, 4, 8, 1, 6, 3, 5, 10, 2, 7, 9)
uniquenum=[]
for x in range(len(number)):
    current=number[x]

    if current not in uniquenum:
        count=0
        for j in range(len(number)):
            if number[j]==current:
                count+=1
        print(f"{current} repeat{count}")
        uniquenum.append(current)


