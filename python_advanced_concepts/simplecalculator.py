import math
print("****Smart Calculator****")

choice=input("Choose any calculation (sqrt,pow,fact,gcd,lcm,logarithm,trignometric values)")
match choice:
    case "sqrt":
        number=int(input("Enter a number to  perform calculation"))
        print(math.sqrt(number))
    case "pow":
        base=int(input("enter a base num"))
        pow1=int(input("enter a power number"))
        print(math.pow(base,pow1))
    case "gcd":
        num1=int(input("enter a num1 :"))
        num2=int(input("enter a num2 :"))
        print(math.gcd(num1,num2))
    case "lcm":
        num3=int(input("enter a num1 :"))
        num4=int(input("enter a num2 :"))
        print(math.lcm(num3,num4))
    case "logarithm":
        choice=input("enter a choice (log,log10,log2)")
        match choice:
            case "log":
                num1=int(input("enter a num :"))
                print(math.log(num1))
            case "log10":
                num1=int(input("enter a num :"))
                print(math.log10(num1))
            case "log2":
                num1=int(input("enter a num :"))
                print(math.log2(num1))
            case __:
                print("invalid log function")
    case "trignometric":
        choice=input("enter a choice(sin,cos ,tan)")
        match choice:
            case "sin":
                num1=float(input("enter a value "))
                print(math.sin(num1))
            case "cos":
                num1=float(input("enter a value "))
                print(math.cos(num1))
            case "tan":
                num1=float(input("enter a value "))
                print(math.sin(num1))
    case _:
        print("Invalid choice ")
        raise SyntaxError



        
        
        

