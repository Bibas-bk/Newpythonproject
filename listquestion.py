newlist=[x for x in range(1,10)]
print(newlist)
newlist1=[x**2 for x in  range(1,10) ]
print(newlist1)
newlist2=[x for x in range(1,21) if x%2==0]
print(newlist2)
words = ["apple", "banana", "mango", "orange"]
newlist4=[x.upper() for x in words]
print(newlist4)
newlist5=[len(x) for x in words]
print(newlist5)
newlist6=[x for x in range(1,51) if x%5==0]
print(newlist6)
newlist7=[x**2 for x in range(1,20) if x%2==0]
print(newlist7)
text="programming"
newstr=[ch for ch in text if ch in "aeiou"]
print(newstr)
numbers = [10, -5, 20, -3, 15, -8, 30]
newnum=[x for x in numbers if x<0]
print(newnum)
words = ["cat", "apple", "dog", "banana", "book"]
newwords=[x for x in words if len(x)>4]
print(newwords)
newnwg=[0 for x in numbers if x<0]
print(newnwg)

newlist9=[(x,x**2) for x in range(1,6)]
print(newlist9)
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]
newlist11=[x for x in a if x in b]
print(newlist11)
numbers1 = [[1, 2], [3, 4], [5, 6]]
newlist12=[x for sublist in numbers1 for x in sublist]
print(newlist12)
words = ["apple", "banana", "ant", "orange", "animal"]
newlist13=[x for x in words if x.startswith("a")]
print(newlist13)
a = [1, 2, 3]
b = [4, 5]
pair=[[x,y] for x in a for y in b]
print(pair)
celsius = [0, 10, 20, 30, 40]
franheit=[(x*9/5)+32 for x in celsius]
print(franheit)
table=[[x*i for x in range(1,6)] for i in range(1,11)]
print(table)
num3=[1,2,3,5,3,2,5,5]
rmo=[x for x,i in enumerate(num3) if x not in num3[:i]]
print(rmo)
numbers = (10, 20, 30, 10, 40, 10, 20, 30, 10)

most_frequent = max(numbers, key=numbers.count)

print("Most frequent number:", most_frequent)
print("Frequency:", numbers.count(most_frequent))