print("take a three angle as input")
angle1=float(input("enter a angle1"))
angle2=float(input("enter a angle2"))
angle3=float(input("enter a angle3"))
total=angle1+angle2+angle3
if total==180:
    if angle1<90 and angle2<90 and angle3<90:
        print("it is a  acute angle triangle")
    elif angle1==90 or angle2==90 or angle3==90:
        print("it is a right angle triangle")
    elif angle1>90 or angle2>90 or angle3>90:
        print("it is obtuse angle triangle")
    else:
        pass
else:
    print("Impossible triangle")