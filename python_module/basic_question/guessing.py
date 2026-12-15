import random
number=random.randint(1,100)

print("Welcome to our guessing game")
atempt=0

while True:
    guess=int(input("enter an any number 1-100"))
    atempt+=1
    if guess<number:
        print("Your guess number is low")
    elif guess>number:
        print("Your guess number is high")
    else:
        print(f"Congratulation you have guess the correct num in {atempt}")
        break
