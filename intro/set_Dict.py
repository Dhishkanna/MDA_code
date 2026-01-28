student = {
    "name": "Dhinesh",
    "age": 25,
    "course": "Python"
}
print(student)


print(student["name"])        # Direct key access
print(student.get("course"))  # Using get() method


student["age"] = 26            # update
student["city"] = "Chennai"    # add
del student["course"]          # delete key-value pair
print(student)



# SET

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)