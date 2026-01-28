name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hello,", name)
print("You are", age, "years old.")




# FILE read & write
file = open("sample.txt", "w")
file.write("Hello, Python!\n")
file.write("This is a new file.")
file.close()



# FILE read & write

file = open("sample.txt", "w")
file.write("Hello, Python!\n")
file.write("This is a new file.")
file.close()


# Reading from a File

file = open("sample.txt", "r")
content = file.read()
file.close()
print(content


# Appending to Files
#     ->   Appending means adding new data to an existing file without deleting old content.

with open("sample.txt", "a") as file:
    file.write("\nAppended line 1.")
    file.write("\nAppended line 2.")


# Writing Binary Files

data = bytes([65, 66, 67, 68])   # ->  Binary representation of ABCD

# Write binary data
with open("binary_file.bin", "wb") as file:
    file.write(data)

# Read binary data
with open("binary_file.bin", "rb") as file:
    content = file.read()
    print(content)