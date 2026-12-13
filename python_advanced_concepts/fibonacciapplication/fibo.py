
def fibo(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)
n1=input("enter a value of n to find required term ")
for i in range(n1):
   print(fibo(i),",")
   