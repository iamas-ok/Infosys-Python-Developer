#  A namespace is collection of name and object they point to 
# every name ( varibal , function) lives in name space .
# pythonstore a namespace  like dictionary.
#  the same name can exit in diffrent namespace without clashing

# type in accessing order
# 1 local -- current function
# 2 enclosing -- outer function
# 3 global-- top of your file
# 4 Built in -- print, len, int
"""x= "global"
def outer():
        x= "enclosing"
        def inner():
                x= "local"
                print(x)
        inner()
        print(x)
outer()
print(x)
print(len("python"))
"""

# comman error and hoe to fix
# unboundLocalError
# n=  1
# def f():
#     n += 1
# f()

# resolve 
"""n=  1
def f():
    global n
    n += 1
f()"""

# nameErrro
# def f():
#     y = 5
# f()
# print(y)

# resove

"""def f():
    y = 5
    return y
y=f()
print(y)"""

# SyntaxError(nonlocal)
# def outer():
#     def inner():
#         nonlocal z

"""def outer():
    z= 10
    def inner():
        nonlocal z
        x= 30
        print(x)
    inner()
    print(z)
outer()"""


