# Bank deposit and withdraw methods
class BankAccount:
    def __init__(self,owner,balance):
       self.owner= owner
       self.balance=balance
    def deposite(self,amount):
        self.balance+=amount
        print(f"Deposited {amount}.new balance: {self.balance}")   
    def withdraw(self,amount):
          if amount <= self.balance :
              self.balance-= amount
              print(f"withdrew {amount}. Remaining balance:{self.balance}")
          else:
              print("Insufficient balance")


acc=BankAccount("Kartik", 1000)
acc.deposite(0)
acc.withdraw(100)