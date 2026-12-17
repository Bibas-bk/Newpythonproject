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
            case "circumference":
                r=float(input("enter a value of radius"))
                print(2*math.pi*r)
            case _:
                raise SyntaxError
    case "triangle":
        x=float(input("enter a value of b"))
        y=float(input("enter a value of h"))
        print("area:",1/2*x*y)
    case "sphere":
        r=float(input("enter a value of radius"))
        print("volume:",4/3*math.pi*pow(r,3))
    case "cylinder":
        r=float(input("enter a value of radius"))
        h=float(input("enter a value of h"))
        print("volume:",math.pi*pow(r,2)*h)
    case "dcal":
        x1=float(input("enter a value of x1"))
        x2=float(input("enter a value of x2"))
        y1=float(input("enter a value of y1"))
        y2=float(input("enter a value of y2"))
        print("distance:",math.sqrt(pow((x2-x1),2)+pow((y2-y1),2)))
    case "hcal":
        x=float(input("enter value"))
        y=float(input("enter value"))
        print("hcal",math.sqrt(pow(x,2)+pow(y,2)))
    case _:
        raise SyntaxError


    
        