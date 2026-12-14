array=["ram","shyam","hari","shiva"]
#accesing elements of array
x=array[0]
print(x)
#modifying the array elements
array[1]="binod"
print(array)
#finding the length of array
x=len(array)
print(x)
#looping array elements
for x in array:
    print(x)
#adding elements to array
array.append("bipin")
print(array)
#removing elements from array
array.pop(1)#pop takes only integer value
print(array)
#we can use remove() also to delete
array.remove("binod")
print(array)
