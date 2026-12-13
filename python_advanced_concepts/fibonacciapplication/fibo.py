
def fibo(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)
n1=int(input("enter a value of n to find required term "))
for i in range(n1):
   print(fibo(i),end=" ")

print("fibonacci series using generators")
def fibonacci_gen(n):
    a, b=0, 1
    for i in range(n):
        yield a
        a,b=b,a+b
n=int(input("enter a value of n"))
for num in fibonacci_gen(n):
    print(num,end=" ")