name="Ashok Kumar"
roll_no= 38
branch="Artificial Intelligence and Data Science"
college = "ACEIT"

print(name)
print(roll_no)
print(branch)
print(college)

data = {
    "integer" : 10,
    "float" : 10.5,
    "string" : "hello",
    "boolean" : True,
    "list" : [1,2,3],
    "tuple" : (4,5,6),
    "set" : {7,8,9},
    "dictionary" : {"name" : "Deepak"},

}

print(*data.values())