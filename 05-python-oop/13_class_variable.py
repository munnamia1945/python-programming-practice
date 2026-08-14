class Student:
    university="Dhaka International University"

    def __init__(self,name):
        self.name=name

name=input("Enter name: ")

s=Student(name)

print("Name =",s.name)
print("University =",Student.university)
print("This code executed by MD MUNNA MIA")
