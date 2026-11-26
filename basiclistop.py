print("Student Marks Mangement")
n=int(input("Enter a number of student"))
Students=[]
for x in range(n):
    name=input("enter a name of student")
    marks=float(input("enter a marks of student"))
    Students.append([name,marks])

print("***Calculate the average marks***")
avg=0
Marks=[student[1] for student in Students]
for i in Marks:
    avg+=i/len(Marks)
print(f"Avg marks is {avg}")


print("find the maximum marks")
highest=Marks[0]
for x in Marks:
    if x>highest:
        highest=x

print(f"Highest marks of student is {highest}")
print("lowest marks of student")
lowest=Marks[0]
for x in Marks:
    if x<lowest:
        lowest=x

print(f"lowest marks of student is {lowest}")
print("Result of student according to the marks")
Students.sort(key=lambda x:x[1],reverse=True)
print(Students)
print("Display students who scored marks above the average are:")
print([x for x in Students if x[1]>avg])


