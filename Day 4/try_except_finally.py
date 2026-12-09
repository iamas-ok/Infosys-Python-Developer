
try:
    file = open('example.txt', 'r')
    content = file.read()

except FileNotFoundError:
    print("This file was not found")

except IOError:
    print("An I/O error occurred")

else:
    print("File content:")
    print(content)

finally:
    try:
        file.close()
        print("File closed successfully")
    except NameError:
        pass
