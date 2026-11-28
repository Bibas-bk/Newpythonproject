tple=(1,2,3,4,5,6,7,8,9,10)
print(max(tple))
print(min(tple))
sum=0
for x in tple:
    sum+=x
print(f"sum of number in tuple is{sum}")
print(f"avg of tuple is{sum/len(tple)}")

#sort the tuple
tple1=tuple(sorted(tple))
print(tple1)
tple2=tuple(sorted(tple,reverse=True))
print(tple2)
#remove the duplicat tuples
duptup=(1,2,4,5,6,3,4,6,2)
tup=set(duptup)
print(tup)
numbers=(1,2,4,5,6,7,8,9,10)
even=[]
odd=[]
for x in numbers:
  
    if x%2==0:
        even.append(x)
    else:
        odd.append(x)    
        
print(tuple(even))    
print(tuple(odd)) 
#findig the largest and second largest num in python
print(max(numbers))
secondlargest=numbers[0]
for x in numbers:
    if x>secondlargest and x<max(numbers):
        secondlargest=x
print(secondlargest)  
      



    