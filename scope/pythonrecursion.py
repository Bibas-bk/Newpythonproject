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
print("sum of elements of list using recursion")
def sum(numbers):
    if len(numbers)==0:
        return 0
    else:
        return numbers[0]+sum(numbers[1:])

my_list=[1,2,3,4,5,6,5]
print(sum(my_list))

print("finding a maximum numbers using a list")
def max(numbers):
    if len(numbers)==1:
        return numbers[0]
    else:
        max1=max(numbers[1:])
        return numbers[0] if numbers[0]>max1 else max1

numbers1=[1,2,3,5,6,34,45,12]
print(max(numbers1))
#checking a recursion limit
import sys
print(sys.getrecursionlimit())
