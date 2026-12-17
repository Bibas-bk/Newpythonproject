import math
print("***geometry calculator****")
choice=input("enter a choice(circle,triangle,sphere,cylinder,dcal,hcal)")
match choice:
    case "circle":
        choice1=input("enter what do you want to calculate(area,volume,circumference)")
        match choice1:
            case "area":
                r=float(input("enter a value of radius"))
                print(math.pi*pow(r,2))
            case "volume":
                r=float(input("enter a value of radius"))
                print(4/3*math.pi*pow(r,3))
            case "circumference":
                r=float(input("enter a value of radius"))
                print(2*math.pi*r)
            case _:
                raise SyntaxError
    case "triangle":
        x=float(input("enter a value of b"))
        y=float(input("enter a value of h"))
        print(1/2*x*y)
    
        