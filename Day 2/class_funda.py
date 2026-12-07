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



    