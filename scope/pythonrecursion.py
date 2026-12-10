print("simple count down function")
def countdown(n):
    if n<=0:
        print("done")
    else:
        print(n)
        countdown(n-1)

countdown(10)