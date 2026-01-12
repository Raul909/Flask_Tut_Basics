"""
Python Basics - Example Code
Run this file to see various Python concepts in action.

Usage: python basics.py
"""

# ============================================
# 1. VARIABLES AND DATA TYPES
# ============================================
print("=" * 50)
print("1. VARIABLES AND DATA TYPES")
print("=" * 50)

# Different data types
name = "Alice"          # String
age = 25                # Integer
height = 5.7            # Float
is_student = True       # Boolean

print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is Student: {is_student} (type: {type(is_student).__name__})")

# Type casting
price_str = "19.99"
price_float = float(price_str)
print(f"\nConverted '{price_str}' to {price_float}")


# ============================================
# 2. DATA STRUCTURES
# ============================================
print("\n" + "=" * 50)
print("2. DATA STRUCTURES")
print("=" * 50)

# Lists
fruits = ["apple", "banana", "cherry"]
print(f"\nList: {fruits}")
fruits.append("orange")
print(f"After append: {fruits}")

# Tuples
coordinates = (10, 20)
print(f"\nTuple: {coordinates}")
x, y = coordinates  # Unpacking
print(f"Unpacked: x={x}, y={y}")

# Sets
numbers = {1, 2, 2, 3, 3, 3}
print(f"\nSet (unique values): {numbers}")

# Dictionaries
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
print(f"\nDictionary: {person}")
print(f"Name from dict: {person['name']}")


# ============================================
# 3. CONTROL FLOW
# ============================================
print("\n" + "=" * 50)
print("3. CONTROL FLOW")
print("=" * 50)

# If/elif/else
score = 85
print(f"\nScore: {score}")
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Grade: {grade}")

# For loop
print("\nFor loop (1-5):")
for i in range(1, 6):
    print(f"  {i}", end=" ")
print()

# While loop
print("\nWhile loop (countdown):")
count = 5
while count > 0:
    print(f"  {count}", end=" ")
    count -= 1
print(" Liftoff!")

# List comprehension
squares = [x**2 for x in range(1, 6)]
print(f"\nSquares (comprehension): {squares}")


# ============================================
# 4. FUNCTIONS
# ============================================
print("\n" + "=" * 50)
print("4. FUNCTIONS")
print("=" * 50)


def greet(name, greeting="Hello"):
    """Returns a greeting message."""
    return f"{greeting}, {name}!"


print(f"\n{greet('Alice')}")
print(f"{greet('Bob', 'Good morning')}")


# *args example
def add_all(*numbers):
    """Sum all given numbers."""
    return sum(numbers)


print(f"\nSum of 1,2,3: {add_all(1, 2, 3)}")
print(f"Sum of 1-5: {add_all(1, 2, 3, 4, 5)}")

# Lambda function
square = lambda x: x ** 2
print(f"\nLambda square(4): {square(4)}")


# ============================================
# 5. WORKING WITH FILES
# ============================================
print("\n" + "=" * 50)
print("5. FILE HANDLING")
print("=" * 50)

# Writing to a file
filename = "example_output.txt"
with open(filename, "w") as f:
    f.write("Hello from Python!\n")
    f.write("This is line 2.\n")
print(f"\nWrote to '{filename}'")

# Reading from a file
with open(filename, "r") as f:
    content = f.read()
print(f"Content:\n{content}")

# Clean up
import os
os.remove(filename)
print(f"Cleaned up '{filename}'")


# ============================================
# BONUS: FizzBuzz (1-20)
# ============================================
print("\n" + "=" * 50)
print("BONUS: FizzBuzz (1-20)")
print("=" * 50)

for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz", end=" ")
    elif i % 3 == 0:
        print("Fizz", end=" ")
    elif i % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(i, end=" ")
print()

print("\n" + "=" * 50)
print("Examples complete! 🎉")
print("=" * 50)
