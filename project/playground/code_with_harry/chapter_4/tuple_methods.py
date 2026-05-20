# Tuple Methods and Operations in Python

# Tuples are immutable sequences - they cannot be changed after creation
# Syntax: use parentheses () instead of brackets []

# Creating a tuple
my_tuple = (1, 2, 3, "hello", True)

# Tuple with single element (needs trailing comma)
single_tuple = (42,)  # Without comma, it's just an integer in parentheses

# Accessing elements (same as lists)
first = my_tuple[0]       # 1
slice_tuple = my_tuple[1:3]  # (2, 3)

# Tuple methods:
# 1. count() - returns number of occurrences of a value
count = my_tuple.count(1)  # 1 (counts True, which is treated as 1)
print(f"count(1): {count}")

# 2. index() - returns first index of a value (raises ValueError if not found)
index = my_tuple.index("hello")  # 3
print(f"index('hello'): {index}")

# Tuple operations (these create NEW tuples, don't modify original):
# Concatenation
combined = (1, 2) + (3, 4)  # (1, 2, 3, 4)

# Repetition
repeated = ("Hi",) * 3  # ("Hi", "Hi", "Hi")

# Membership testing
is_in = 1 in my_tuple  # True

# Length
length = len(my_tuple)  # 5

# Tuple unpacking
a, b, c = (1, 2, 3)  # a=1, b=2, c=3

# Multiple assignment (common use)
x, y = 10, 20  # x=10, y=20

print(f"Combined: {combined}")
print(f"Repeated: {repeated}")
print(f"Length: {length}")
print(f"x={x}, y={y}")

# Why use tuples over lists?
# - Tuples are faster (immutable, Python can optimize)
# - Tuples can be used as dictionary keys
# - Data integrity (can't be accidentally modified)