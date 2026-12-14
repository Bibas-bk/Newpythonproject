#Printing a list into reverse order
numbers=[10,20,30,40,50]
myit=sorted(iter(numbers),reverse=True)
reversed=[]
for x in myit:
    reversed.append(x)
print(reversed)

#countdown iterator
class countdown:
    def __iter__(self):
        self.a=5
        return self
    def __next__(self):
        if self.a>=1:
            x=self.a
            self.a-=1
            return x
        else:
            raise StopIteration

c1=countdown()
iter1=iter(c1)
for x in iter1:
    print(x,end=" ")
