class bankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance  #instance attributes

    def deposit(self,amount):
        if(amount<=0):
            print("invalid amount")
        else:
            self.balance+=amount

    def withdraw(self,amount):
        if(amount<=0):
            print("invalid amount")
        elif(amount>self.balance):
            print("insufficient balance")
        else:
            self.balance-=amount

    def display_bal(self):
        return self.balance


b1=bankAccount("shivam",1000000000)
b2=bankAccount("shivesh",1000000000)
b1.deposit(20000000000)
b1.withdraw(300000)
print(f"balance of b1 is {b1.display_bal()}")
print(f"balance for b2 is {b2.display_bal()}")