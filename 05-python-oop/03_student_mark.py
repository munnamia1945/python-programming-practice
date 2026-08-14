class Student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def result(self):
        if self.mark>=40:
            print("Pass")
        else:
            print("Fail")

name=input("Enter name: ")
mark=float(input("Enter mark: "))

s=Student(name,mark)
s.result()
print("This code executed by MD MUNNA MIA")
