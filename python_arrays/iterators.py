#all the list ,tuples and dictionaries all iterable object
fruits=("apple","mango","banana","pineapple")
demo=iter(fruits)
print(next(demo))
print(next(demo))
print(next(demo))

#demo program of __iter__ and __next__
class mynumber:
    def __iter__(self):
        self.a="ram"
        return self
    def __next__(self):
        x=self.a
        self.a+="GI"
        return x

mynum=mynumber()
myiter=iter(mynum)
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
#stop iteration
class mynumber:
    def __iter__(self):
        self.a=1
        return self
    def __next__(self):
        if self.a<=20:
          x=self.a
          self.a+=1
          return x
        else:
            raise StopIteration

mynum=mynumber()
myiter=iter(mynum)
for x in myiter:
    print(x)