class BankAccount:
    def __init__(self,balance):
        self.balance=balance

    def deposit(self,amount):
        self.balance=self.balance+amount

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
        else:
            print("Insufficient Balance")

    def display(self):
        print("Balance =",self.balance)

balance=float(input("Enter balance: "))
a=BankAccount(balance)

deposit=float(input("Enter deposit: "))
a.deposit(deposit)

withdraw=float(input("Enter withdraw: "))
a.withdraw(withdraw)

a.display()
print("This code executed by MD MUNNA MIA")
