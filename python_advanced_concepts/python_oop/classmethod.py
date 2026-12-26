class calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        try:
            result=a/b
            if b==0:
                raise ZeroDivisionError
        except:
            print("cannot divide by zero")
        else:
            return result

c1=calculator()
print(c1.add(2,3))
print(c1.sub(3,4))
print(c1.mul(2,3))
print(c1.div(2,0))

print("modifying the properties of an object")
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def celebrate_birthday(self):
        self.age+=1
        print(f"Happy birthday! Now your are {self.age} years old")

p1=Person("Bibas",18)
p1.celebrate_birthday()

#__str__method:it controls what is returned when object is printed
class Animal:
    def __init__(self,name):
        self.name=name
    def __str__(self):
        return f"{self.name}"
a1=Animal("Lion")
print(a1)

#mutliple method work together in class
class Playlist:
    def __init__(self,name):
        self.name=name
        self.songs=[]

    def add_song(self,song):
        self.songs.append(song)
        print(f"added:{song}")
    def remove_song(self,song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed {song} from playlist")
    def display_all(self):
        for song in self.songs:
            print(f"-{song}")

myplay=Playlist("favorite")
myplay.add_song("love me like you do")
myplay.add_song("bala")
myplay.remove_song("bala")
myplay.display_all()