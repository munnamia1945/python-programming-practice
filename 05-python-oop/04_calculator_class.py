class Calculator:
    def add(self,a,b):
        return a+b

    def sub(self,a,b):
        return a-b

    def mul(self,a,b):
        return a*b

a=int(input("Enter a: "))
b=int(input("Enter b: "))

c=Calculator()

print("Add =",c.add(a,b))
print("Sub =",c.sub(a,b))
print("Mul =",c.mul(a,b))
print("This code executed by MD MUNNA MIA")
