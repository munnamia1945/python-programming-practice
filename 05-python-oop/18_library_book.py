class Book:
    def __init__(self,name):
        self.name=name
        self.available=True

    def issue(self):
        if self.available:
            self.available=False
            print("Book Issued")
        else:
            print("Book Not Available")

    def display(self):
        print("Book =",self.name)
        print("Available =",self.available)

name=input("Enter book name: ")

b=Book(name)
b.display()
b.issue()
b.display()
print("This code executed by MD MUNNA MIA")
