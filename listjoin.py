num1=[1,2,3,4,5]
num2=[1,2,3,4,5]
num3=num1+num2
print(num3)
for x in num2:
    num2.append(x)
print(num2)
num1.extend(num2)
print(num1) 
words = ["I", "love", "Python"]
words=" ".join(words)
print(words)
words = ["cat", "apple", "dog", "banana", "book"]
for x in words:
    if len(x)>4:
        words=" ".join(words)
print(words)  
words1 = ["Python", "", "is", "", "easy"]
for x in words1:
    if x=="":
        words.remove("")
        words=" ".join(words)
        
              