# single inheritance
class animal:
    def speak (self):
        print("Animal Speaks")

class Dog(animal):
    def bark(self):
        print("Dog bark")

d = Dog()
d.speak()
d.bark

# multipal

class Flayer:
    def fly(self):
        print("Flying")
class swimmer:
    def swim(self):
        print("Swimming")

class Duck(Flayer,swimmer):
    pass
d= Duck()
d.fly()
d.swim()

# multilevel
# herarical
# hybride