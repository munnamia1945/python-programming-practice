class ATM:
    def __init__(self,balance):
        self.balance=balance

    def deposit(self,amount):
        self.balance=self.balance+amount

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    def display(self):
        print("Current Balance =",self.balance)

balance=float(input("Enter balance: "))
a=ATM(balance)

choice=int(input("1.Deposit 2.Withdraw: "))

if choice==1:
    amount=float(input("Enter amount: "))
    a.deposit(amount)
elif choice==2:
    amount=float(input("Enter amount: "))
    a.withdraw(amount)

a.display()
print("This code executed by MD MUNNA MIA")
