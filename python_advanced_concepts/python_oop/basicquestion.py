class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def Area(self):
        print("AREA:",self.length*self.breadth)
    def Perimeter(self):
        peri=2*(self.length+self.breadth)
        print("Perimeter:",peri)
l=float(input("enter the length of rectangle:"))
b=float(input("enter the breadth of rectangle:"))
c1=Rectangle(l,b)
c1.Area()
c1.Perimeter()


import math
class Circle:
    def __init__(self,radius):
        self.radius=radius
    def Area(self):
        area=math.pi*pow(self.radius,2)
        print("Area:",area)
    def Circumference(self):
        C=2*math.pi*self.radius
        print("Circumference:",C)

d1=Circle(4)
d1.Area()
d1.Circumference()