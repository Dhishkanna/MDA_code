

file 1
import mymodule
print(mymodule.greet("Alice"))

file 2

def greet(name):
    return "Hello " + name



# Collections named tuples, default dicts

from collections import namedtuple

# Define a namedtuple
Student = namedtuple("Student", ["name", "age", "grade"])

# Create an object
s1 = Student("Alice", 20, "A")

print(s1.name)
print(s1.age)
print(s1)


