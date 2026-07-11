# Bank Account Management
# Problem Statement: Write a Python program to create a class BankAccount that supports the following:

# Creating an account with an initial balance Depositing money Withdrawing money (only if enough balance is available) Displaying the account balance.


class BankAccount:

    def __init__(self,initialb,dmoney,wmoney):
        self.in_balance = initialb
        self.deposited_money = dmoney
        self.withdraw_amount = wmoney
        
    def deposit_money(self):
        self.in_balance = self.in_balance + self.deposited_money
    def withdrawn_money(self):
       if self.in_balance >= self.withdraw_amount:
           self.in_balance = self.in_balance - self.withdraw_amount
           return self.in_balance
       else:
        print("insufficient balance")
        
    def display(self):
        print("deposited amount",self.deposited_money)
        print("withdrawn amount",self.withdraw_amount)
        print("account balance",self.in_balance)
      
      
a1=BankAccount(5000,2000,3000)
a1.deposit_money()
a1.withdrawn_money()
a1.display()