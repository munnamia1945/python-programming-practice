class Student:
    def __init__(self,mark):
        self.__mark=mark

    def get_mark(self):
        return self.__mark

    def set_mark(self,mark):
        self.__mark=mark

mark=float(input("Enter mark: "))

s=Student(mark)

print("Mark =",s.get_mark())

new_mark=float(input("Enter new mark: "))
s.set_mark(new_mark)

print("New Mark =",s.get_mark())
print("This code executed by MD MUNNA MIA")
