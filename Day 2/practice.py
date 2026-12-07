# 1
a= 5
def f():
    a = 10
    print(a)

f()
print(a)

# 2
total = 0
def add(n):
    global total
    total = total  + n

add(5)
print(total)

# 3
def outer():
    n= 1 
    def inner():
        nonlocal n
        n = n + 3
    inner()
    inner()
    return n
print(outer())