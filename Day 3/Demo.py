from datetime import datetime
#  1 create a new log file
with open ("Demo.txt", "w") as file:
    timestamp = datetime.now()
    file.write(f"log created on {timestamp}\n")

print("Log file create sucessfully!")


# 2 append 5 log entres

def add_log():
    events =  [
        "User loged in",
        "user viewed login page ",
        "user log out",
        "System backup compleatd",
        "User changed password"
    ]
    with open ("Demo.txt", "a") as file:
        for event in events:
            timestamp = datetime.now()
            file.write(f"{event} - {timestamp}\n")

print("five log entres added")
add_log()

# read complte file
with open ("Demo.txt", "r") as file:
    print(file.read())

# read from 3rd entry t Ene of file 
print("\n Reading from 3rd entry to Eof;")
with open ("Demo.txt", "r") as file:
    file.readline()
    file.readline()
    print(file.read())


