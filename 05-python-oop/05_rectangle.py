class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        return self.length*self.width

length=float(input("Enter length: "))
width=float(input("Enter width: "))

r=Rectangle(length,width)

print("Area =",r.area())
print("This code executed by MD MUNNA MIA")
