def outer():
    msg= "Hi from outer"
    def inner() :
        print("from inner", msg)
    inner()

outer()