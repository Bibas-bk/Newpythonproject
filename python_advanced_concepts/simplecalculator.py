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
    
