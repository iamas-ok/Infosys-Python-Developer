def product(a,b):
    p = a*b
    print(p)
def product(a, b, c=1):
    p = a*b*c
    print(p)

product(4,5)
product(4,8,6)

def product(*args):
    result = 1
    for i in args:
        result *=i
    print(result)


product(4,5)
product(4,8,6)