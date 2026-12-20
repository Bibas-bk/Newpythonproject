import re
#finding digit in given string
string="Ram has 29 books and 5 pens"
y=re.findall(r'\d',string)
print(y)
#finding all vowels
string1="Hello python programming"
vowels=re.findall(r'[aeiou]',string1)
print(vowels)
print(len(vowels))
#finding a words starting with A
sentence="Apple is fruit and Ant is an insect"
ram=re.search(r'\bA\w+',sentence)
print(ram.group())
#finding all captial letters
input1="Hello PYTHON world"
g=re.findall(r"[A-Z]",input1)
print(g)
#count the number of space
input2=input("enter a some sentence")
d=re.findall(r'\s',input2)
print(len(d))