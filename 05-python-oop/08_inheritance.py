class Person:
    def __init__(self,name):
        self.name=name

    def display_name(self):
        print("Name =",self.name)

class Student(Person):
    def __init__(self,name,id):
        super().__init__(name)
        self.id=id

    def display(self):
        self.display_name()
        print("ID =",self.id)

name=input("Enter name: ")
id=input("Enter ID: ")

s=Student(name,id)
s.display()
print("This code executed by MD MUNNA MIA")
