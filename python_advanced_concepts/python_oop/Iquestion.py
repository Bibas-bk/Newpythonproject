class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder=account_holder
        self.account_number=account_number
        self.balance=balance
    def deposit(self,amount):
        if amount>0:
            self.balance=self.balance+amount
            print("Amount deposit successfully")
            print("Your total balance is:",self.balance)
        else:
            print("please enter the positive amount")
    def withdraw(self,amount):
        if self.balance-amount>=1000:
            self.balance=self.balance-amount
            print("Amount withdrawn successfully")
            print("Your current balance is ",self.balance)
        else:
            print("Insufficient balance")
    def details(self):
        print("Account_holder:",self.account_holder)
        print("Account_number:",self.account_number)
        print("Your current balance is:",self.balance)

b1=BankAccount("ram",12343434,40000)
b1.deposit(400)
b1.withdraw(3000)
b1.details()