#create a set using {}

companies = {"apple","Google", "Microsoft", "apple", "BMW", "Google"}
print(type(companies))
print(companies)

list = [12,45,65,65,87,98,65]

s = set(list)

print(s)
print(type(s)) 


# Blank set
b = set()
print(type(b))

# to count the number of elements

print(len(s))

# to get the maximum element
print(max(s))

# to get the minimum element
print(min(s))

#Methods

# add 

s.add(46)
print(s)

# remove or discard

s.remove(98)
print(s)

s.discard(46)
print(s)

# Difference between remove and discard is if we use remove and the element is not present in set it will throw an error. but discard doesn't throw any error.

# delete arbitrary element in element
s.pop()

print(s)

# union & intersection

old_prices = {34,56,67,23, 65}
new_prices = {79,23,65,78,21}

print(old_prices.union(new_prices))


print(old_prices.intersection(new_prices))

