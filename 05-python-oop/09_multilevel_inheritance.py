class Person:
    def person(self):
        print("This is Person")

class Student(Person):
    def student(self):
        print("This is Student")

class GraduateStudent(Student):
    def graduate(self):
        print("This is Graduate Student")

s=GraduateStudent()
s.person()
s.student()
s.graduate()
print("This code executed by MD MUNNA MIA")
