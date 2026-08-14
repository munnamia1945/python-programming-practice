class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def animal_sound(animal):
    animal.sound()

d=Dog()
c=Cat()

animal_sound(d)
animal_sound(c)
print("This code executed by MD MUNNA MIA")
