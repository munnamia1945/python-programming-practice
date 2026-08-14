class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print("Name =",self.name)
        print("Salary =",self.salary)

name=input("Enter name: ")
salary=float(input("Enter salary: "))

e=Employee(name,salary)
e.display()
print("This code executed by MD MUNNA MIA")
