# f = open("content.txt","r")
# print(f.read())

# w = open("content.txt","w")
# w.write("I am from sikar.")

# a= open("content.txt", "a+")
# a.write("\n my name is ashok")
# a.seek(0)  # Move pointer to beginning
# print(a.read())

with open ("newwithx.txt","x") as file:
    file.write("This file created with x")



