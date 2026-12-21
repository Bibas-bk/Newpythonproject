#try block lets you test a block of code for errors
#except block lets you to handle to error
try:
    print(x)
except:
    print("x is not defined")
finally:
    print("Follow thr traffic rules")

#if try block doesnot contain any error
try:
    print("hello")
except:
    print("something went wrong")
#trying to open and write to file that is not writable
try:
    f=open("demonate.py")
    try:
        f.write("ram is good boy")
    except:
        print("cannot write to file")
    finally:
        f.close()
except:
    print("file doesnot exist so it cannot open")

#raise the exception
while True:
  num=int(input("enter some num"))
  if num<0:
    raise Exception("your num is a negative please enter a valid num")
  else:
      print("you sucessfully enter correct num ")
      break