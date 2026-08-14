class Student:
    count=0

    def __init__(self,name):
        self.name=name
        Student.count=Student.count+1

    @classmethod
    def total_student(cls):
        return cls.count

n=int(input("Enter number of student: "))

for i in range(n):
    name=input("Enter name: ")
    Student(name)

print("Total Student =",Student.total_student())
print("This code executed by MD MUNNA MIA")
