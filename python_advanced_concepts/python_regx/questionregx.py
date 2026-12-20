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