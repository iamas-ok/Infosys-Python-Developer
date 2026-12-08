name  = "INDIA"
iterat = iter(name)
print(next(iterat))
print(next(iterat))
print(next(iterat))
print(next(iterat))
print(next(iterat))


class CustomRange:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step= step

        if step ==0:
            raise ValueError("Step cannot be Zero")

    def __iter__(self):
        return self
    def __next__(self):
        if self.step>0:
            if self.current >= self.stop:
                raise StopIteration

        else:
            if self.current <= self.stop:
                raise StopIteration
        value = self.current
        self.current += self.step
        return value
#  positive step
obj1  = CustomRange(1,10,2)
for num in obj1:
    print(num)

# Negative step
obj2 = CustomRange(10,0,-2)
for num in obj2:
    print(num)

for num in CustomRange(2,11,2):
    print(num)