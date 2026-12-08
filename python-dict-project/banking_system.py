
accounts = {
    1001: {
        "name": "Ram",
        "balance": 5000,
        "account_type": "Saving"
    },
    1002: {
        "name": "Shyam",
        "balance": 10000,
        "account_type": "Current"
    },
    1003: {
        "name": "Hari",
        "balance": 8000,
        "account_type": "Saving"
    }
}
print("deposit money")
account_no=int(input("enter your account no "))
if account_no in accounts.keys():
    amount=int(input("enter a amount to deposit"))
    if amount>0:
        accounts[account_no]["balance"]+=amount
        print("Money deposited sucessfully")
        print(f"Your total balance is {accounts[account_no]['balance']}")
    else:
        print("please enter a amount greater than zero")
else:
    print("invalid account no") 

print("withdraw money")

account_no=int(input("enter your a acoount no"))
if account_no in accounts.keys():
    amount1=int(input("enter amount to withdraw"))
    if accounts[account_no]["balance"]-amount1>=2000:
        accounts[account_no]["balance"]-=amount1
        print("withdrawn sucessfully")
        print(f"Your remaining balance is {accounts[account_no]['balance']}")
    else:
        print("insufficient balance")
else:
    print("invalid account no")    

print("Checking balance of account")
c_no=int(input("enter a account no:"))
if c_no in accounts.keys():
    print("Your current balance is:",accounts[c_no]["balance"])

print(accounts)