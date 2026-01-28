colors = ("red", "green", "blue")
print(colors[0])



# LOOP

for i in range(5):
    print(i)


nums = list(range(1, 6))
print(nums)



# create iterator

my_list = [10, 20, 30]
it = iter(my_list)    # create iterator
print(next(it))       # get first element
print(next(it))       # get second element
print(next(it))       # get third element


# gearator

def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(5):
    print(num)

# Comprehensions

squares = [x*x for x in range(1, 6)]
print(squares)

# Lambda

add = lambda a, b: a + b
print(add(5, 3))

# MAP & Filter

nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x*x, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))

print(squares)
print(evens)