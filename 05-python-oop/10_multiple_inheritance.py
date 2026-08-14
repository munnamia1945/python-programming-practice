class A:
    def show_a(self):
        print("Class A")

class B:
    def show_b(self):
        print("Class B")

class C(A,B):
    def show_c(self):
        print("Class C")

c=C()
c.show_a()
c.show_b()
c.show_c()
print("This code executed by MD MUNNA MIA")
