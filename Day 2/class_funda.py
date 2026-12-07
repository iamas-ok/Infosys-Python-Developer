class student():
    def __init__(self,name):
        self.name = name
    def showself(self):
        print(" Hiii!", self.name)
s1 = student("Ashok kumar")
s1.showself()


class car():
    def __init__(self, brand, colour):
        self.brand = brand
        self.colour = colour
    def describe(self):
        print(self.brand, self.colour)

car1 = car("Toyota","Red")
car2 = car("Tesla", "Gray")
car1.describe()
car2.describe()


# create object targen of human class an ddisplay information using display_info() function
class human():
    def __init__(self, name, age , gender):
        self.name = name
        self.age= age
        self.gender = gender

    def display_info(self):
        print(self.name, self.age, self.gender)

h1= human("Targen", 23, "Male") 
h1.display_info()       
# h1.name = "asdasd"
# h1.age = 89
# h1.gender = "Female"
# h1.display_info()
print(h1.age)
del h1.age
print(hasattr(h1,"age"))
