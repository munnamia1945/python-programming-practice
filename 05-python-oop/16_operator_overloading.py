class Number:
    def __init__(self,n):
        self.n=n

    def __add__(self,other):
        return self.n+other.n

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))

x=Number(a)
y=Number(b)

print("Addition =",x+y)
print("This code executed by MD MUNNA MIA")
