"""number={1,2,4,5,6}
print(number)
list1=[1,2,4,3,2,5,6,7,3,2,4,]
unique=set(list1)
strig=input("enter a string")
strgig=set(strig)
print(strgig)
sentence=input("enter a  different words")
sentence1=set(sentence)
print(sentence)
a={1,2,4,5,3,5}
b={1,2,4}
print(a.issubset(b))
print(a.issuperset(b))
print(a.isdisjoint(b))
num=[1,2,4,5,6,4,3,3,2,4,5]
unique=set()
duplicate=set()
for x in num:
    if x in unique:
        duplicate.add(x)
    else:
        unique.add(x)    
print(duplicate)
print(unique)
#wo classes have different student names. Find students who attend both classes.
class1={"ram","shyam","bina","rabi","sanjay"}
class2={'shiva','shayam','binay'}
both=class1.intersection(class2)
print(both)
num3={1,2,4,6,7,8,9,10}
number1=set(range(1,10))
missing=number1-num3
print(missing)
sentence23=input("enter a sentence")
count=0
for x in sentence23:
  if x in "aeiou":
     count+=1
print(count)
string1=set(input("enter a string1"))
string2=set(input("enter a string2"))
print(string1.intersection(string2))
paragraph=(input("enter a  paragraph"))
x = paragraph.lower().replace(".", "").split()
unique=set()
duplicate=set()
for x in paragraph:
   if x in unique:
      duplicate.add(x)
   else:
      unique.add(x)
print(duplicate)"""
class1={"ram","shyam","bina","rabi","sanjay"}
class2={'shiva','shyam','binay'}
ram=class1.intersection(class2)

class1.difference_update(ram)
class2.difference_update(ram)
print(class1)
print(class2)
print(class1.__eq__(class2))