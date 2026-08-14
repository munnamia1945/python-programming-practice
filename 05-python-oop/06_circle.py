class Circle:
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.1416*self.radius*self.radius

r=float(input("Enter radius: "))

c=Circle(r)

print("Area =",c.area())
print("This code executed by MD MUNNA MIA")
