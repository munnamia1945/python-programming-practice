class Student:
    def __init__(self,name):
        self.name=name

    def display(self):
        print("Name =",self.name)

name=input("Enter name: ")
s=Student(name)
s.display()
print("This code executed by MD MUNNA MIA")
