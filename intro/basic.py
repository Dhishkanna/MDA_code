python --version


import keyword
print(keyword.kwlist)


age = 18
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")



name = input("Enter your name: ")
print("Hello,", name)



name = "Dhinesh"      # string
age = 25              # integer
height = 5.8          # float
is_student = True     # boolean

print(name, age, height, is_student)
print(type(name), type(age), type(height), type(is_student))