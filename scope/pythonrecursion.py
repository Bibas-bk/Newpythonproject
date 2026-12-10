print("simple count down function")
def countdown(n):
    if n<=0:
        print("done")
    else:
        print(n)
        countdown(n-1)

countdown(10)

#finding a factorial
def factorial(n):
    if n<=1:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))

#finding fibonacci series
def fibo(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)

print(fibo(7))