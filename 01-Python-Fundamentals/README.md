# 📘 Chapter 1: Python Fundamentals

<p align="center">
  <img src="https://www.python.org/static/community_logos/python-logo-generic.svg" alt="Python Logo" width="300"/>
</p>

> **🎯 Goal:** Master the essential building blocks of Python programming that you'll use in every project.

---

## 📋 Table of Contents

- [Introduction](#-introduction)
- [Setup & Installation](#-setup--installation)
- [Variables & Data Types](#-variables--data-types)
- [Data Structures](#-data-structures)
- [Control Flow](#-control-flow)
- [Functions](#-functions)
- [Modules & File Handling](#-modules--file-handling)
- [Practice Exercises](#-practice-exercises)
- [Quick Reference](#-quick-reference)

---

## 🌟 Introduction

Python is a **high-level, interpreted** programming language known for its:

- ✅ **Readable syntax** - Looks almost like English
- ✅ **Beginner-friendly** - Great first language
- ✅ **Versatile** - Web, AI, data science, automation
- ✅ **Large community** - Tons of libraries and support

### Hello, World

Every programming journey starts here:

```python
print("Hello, World!")
```

That's it! No complex setup, no boilerplate code. This simplicity is what makes Python special.

---

## 🔧 Setup & Installation

### Step 1: Install Python

1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Download the latest Python 3.x version
3. Run the installer
   > ⚠️ **Important:** Check "Add Python to PATH" during installation!

### Step 2: Verify Installation

Open your terminal/command prompt:

```bash
python --version
# Output: Python 3.x.x
```

### Step 3: Choose an IDE

| IDE | Best For | Download |
|-----|----------|----------|
| **VS Code** | All-around development | [code.visualstudio.com](https://code.visualstudio.com) |
| **PyCharm** | Python-specific features | [jetbrains.com/pycharm](https://jetbrains.com/pycharm) |
| **IDLE** | Quick scripts (comes with Python) | Already installed! |

---

## 📦 Variables & Data Types

Variables are **containers for storing data**. Python is **dynamically typed** - you don't need to declare the type!

### Basic Data Types

```python
# Integer - Whole numbers
age = 25
year = 2024

# Float - Decimal numbers
price = 19.99
pi = 3.14159

# String - Text (use single or double quotes)
name = "Alice"
greeting = 'Hello!'

# Boolean - True or False
is_active = True
is_deleted = False

# None - Represents "nothing"
result = None
```

### 🔍 Checking Types

```python
print(type(age))      # <class 'int'>
print(type(price))    # <class 'float'>
print(type(name))     # <class 'str'>
print(type(is_active)) # <class 'bool'>
```

### Type Casting (Converting Types)

```python
# String to Integer
user_input = "42"
number = int(user_input)  # 42

# Integer to Float
whole = 5
decimal = float(whole)    # 5.0

# Number to String
age = 25
message = "I am " + str(age) + " years old"

# Float to Integer (truncates decimal)
price = 19.99
rounded = int(price)      # 19
```

> ⚠️ **Common Pitfall:** You can't directly add strings and numbers!
>
> ```python
> "Age: " + 25  # ❌ TypeError
> "Age: " + str(25)  # ✅ "Age: 25"
> f"Age: {25}"  # ✅ "Age: 25" (f-string, recommended!)
> ```

---

## 🗂️ Data Structures

Python has four built-in data structures. Here's when to use each:

```mermaid
flowchart TD
    A[Need to store multiple items?] --> B{Need key-value pairs?}
    B -->|Yes| C[📚 Dictionary]
    B -->|No| D{Need to modify later?}
    D -->|Yes| E{Need unique values?}
    D -->|No| F[📦 Tuple]
    E -->|Yes| G[🎯 Set]
    E -->|No| H[📝 List]
```

### 📝 Lists - Ordered & Mutable

Lists are the most versatile. Think of them as dynamic arrays.

```python
# Creating lists
fruits = ["apple", "banana", "cherry"]
mixed = [1, "hello", 3.14, True]  # Can mix types!
empty = []

# Accessing elements (0-indexed)
print(fruits[0])    # "apple"
print(fruits[-1])   # "cherry" (last item)

# Slicing
print(fruits[0:2])  # ["apple", "banana"]
print(fruits[1:])   # ["banana", "cherry"]

# Modifying
fruits[0] = "avocado"           # Replace
fruits.append("orange")          # Add to end
fruits.insert(1, "blueberry")    # Add at index
fruits.remove("banana")          # Remove by value
popped = fruits.pop()            # Remove & return last
fruits.extend(["grape", "kiwi"]) # Add multiple

# Useful methods
len(fruits)         # Length
fruits.sort()       # Sort in place
fruits.reverse()    # Reverse in place
"apple" in fruits   # Check membership → True/False
```

### 📦 Tuples - Ordered & Immutable

Use when data shouldn't change (like coordinates or RGB colors).

```python
# Creating tuples
coordinates = (10, 20)
rgb_red = (255, 0, 0)
single = (42,)  # Note the comma for single element!

# Accessing (same as lists)
print(coordinates[0])  # 10
x, y = coordinates     # Unpacking → x=10, y=20

# ❌ Cannot modify!
# coordinates[0] = 5   # TypeError!

# Why use tuples?
# 1. Faster than lists
# 2. Can be used as dictionary keys
# 3. Signals "this data won't change"
```

### 🎯 Sets - Unordered & Unique

Perfect for removing duplicates and membership testing.

```python
# Creating sets
unique_numbers = {1, 2, 3, 3, 3}  # Becomes {1, 2, 3}
from_list = set([1, 1, 2, 2, 3])  # Also {1, 2, 3}

# Operations
unique_numbers.add(4)
unique_numbers.remove(1)
unique_numbers.discard(99)  # No error if not found

# Set operations (great for comparisons!)
a = {1, 2, 3}
b = {2, 3, 4}

print(a | b)  # Union: {1, 2, 3, 4}
print(a & b)  # Intersection: {2, 3}
print(a - b)  # Difference: {1}
```

### 📚 Dictionaries - Key-Value Pairs

The most powerful data structure. Like a real dictionary: look up by word (key), get definition (value).

```python
# Creating dictionaries
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

# Accessing values
print(person["name"])           # "John"
print(person.get("age"))        # 30
print(person.get("job", "N/A")) # "N/A" (default if not found)

# Modifying
person["age"] = 31              # Update
person["job"] = "Developer"     # Add new key
del person["city"]              # Delete
popped = person.pop("age")      # Remove & return

# Iterating
for key in person:
    print(key)

for key, value in person.items():
    print(f"{key}: {value}")

# Useful methods
person.keys()    # All keys
person.values()  # All values
person.items()   # All key-value pairs as tuples
```

### 📊 Comparison Table

| Feature | List | Tuple | Set | Dictionary |
|---------|------|-------|-----|------------|
| Ordered | ✅ | ✅ | ❌ | ✅ (Python 3.7+) |
| Mutable | ✅ | ❌ | ✅ | ✅ |
| Duplicates | ✅ | ✅ | ❌ | Keys: ❌ |
| Indexing | ✅ | ✅ | ❌ | By key |
| Use Case | General collection | Fixed data | Unique items | Key-value mapping |

---

## 🔀 Control Flow

Control flow determines which code runs and when.

### If...Elif...Else

```python
age = 18

if age >= 21:
    print("Can drink in the US")
elif age >= 18:
    print("Adult, but can't drink in US")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

#### Comparison Operators

| Operator | Meaning | Example |
|----------|---------|---------|
| `==` | Equal | `5 == 5` → True |
| `!=` | Not equal | `5 != 3` → True |
| `>` | Greater than | `5 > 3` → True |
| `<` | Less than | `3 < 5` → True |
| `>=` | Greater or equal | `5 >= 5` → True |
| `<=` | Less or equal | `3 <= 5` → True |

#### Logical Operators

```python
# and - Both must be True
if age >= 18 and has_license:
    print("Can drive")

# or - At least one must be True
if is_weekend or is_holiday:
    print("No work!")

# not - Inverts the value
if not is_raining:
    print("Go outside!")
```

### For Loops

```python
# Iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Iterate with index
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# Range function
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 5):    # 2, 3, 4
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8 (step of 2)
    print(i)
```

### While Loops

```python
count = 0
while count < 5:
    print(count)
    count += 1  # Don't forget this or infinite loop!

# With break and continue
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == "quit":
        break  # Exit the loop
    if user_input == "skip":
        continue  # Skip to next iteration
    print(f"You entered: {user_input}")
```

### 🎯 List Comprehensions

A Pythonic way to create lists:

```python
# Traditional way
squares = []
for x in range(5):
    squares.append(x ** 2)

# List comprehension (same result!)
squares = [x ** 2 for x in range(5)]  # [0, 1, 4, 9, 16]

# With condition
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# Dictionary comprehension
squared_dict = {x: x**2 for x in range(5)}  # {0: 0, 1: 1, 2: 4, ...}
```

---

## 🔧 Functions

Functions are reusable blocks of code that perform specific tasks.

### Basic Function

```python
def greet(name):
    """
    Greets a person by name.
    
    Args:
        name: The name of the person to greet
    
    Returns:
        A greeting message string
    """
    return f"Hello, {name}!"

# Calling the function
message = greet("Alice")
print(message)  # "Hello, Alice!"
```

### Default Parameters

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Alice"))              # "Hello, Alice!"
print(greet("Alice", "Good morning"))  # "Good morning, Alice!"
```

### *args and **kwargs

When you don't know how many arguments you'll receive:

```python
# *args - Variable positional arguments (as tuple)
def add_all(*numbers):
    return sum(numbers)

print(add_all(1, 2, 3))       # 6
print(add_all(1, 2, 3, 4, 5)) # 15

# **kwargs - Variable keyword arguments (as dictionary)
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")
# name: Alice
# age: 25
# city: NYC

# Combining both
def super_function(*args, **kwargs):
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")
```

### Lambda Functions

Anonymous, one-line functions:

```python
# Traditional function
def square(x):
    return x ** 2

# Lambda equivalent
square = lambda x: x ** 2

# Common use cases
numbers = [1, 4, 2, 5, 3]

# Sort by custom key
sorted_nums = sorted(numbers, key=lambda x: -x)  # Descending

# Filter
evens = list(filter(lambda x: x % 2 == 0, numbers))

# Map
squares = list(map(lambda x: x ** 2, numbers))
```

---

## 📁 Modules & File Handling

### Importing Modules

```python
# Import entire module
import math
print(math.sqrt(16))  # 4.0

# Import specific function
from math import sqrt, pi
print(sqrt(16))  # 4.0

# Import with alias
import pandas as pd
import numpy as np

# Import all (not recommended)
from math import *
```

### Common Built-in Modules

| Module | Purpose | Example |
|--------|---------|---------|
| `math` | Math operations | `math.sqrt(16)` |
| `random` | Random numbers | `random.randint(1, 10)` |
| `datetime` | Date/time handling | `datetime.now()` |
| `os` | Operating system | `os.getcwd()` |
| `json` | JSON handling | `json.loads(data)` |

### File Handling

```python
# Writing to a file
with open("example.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a new line.")

# Reading entire file
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

# Reading line by line
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes \n

# Appending to file
with open("example.txt", "a") as file:
    file.write("\nAppended text!")
```

> 💡 **The `with` statement** automatically closes the file when done - always use it!

#### File Modes

| Mode | Description |
|------|-------------|
| `"r"` | Read (default) |
| `"w"` | Write (overwrites!) |
| `"a"` | Append |
| `"r+"` | Read and write |
| `"rb"` | Read binary |
| `"wb"` | Write binary |

---

## 📝 Practice Exercises

### Exercise 1: FizzBuzz

Print numbers 1-100. For multiples of 3 print "Fizz", multiples of 5 print "Buzz", both print "FizzBuzz".

<details>
<summary>💡 Solution</summary>

```python
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

</details>

### Exercise 2: Word Counter

Count the frequency of words in a sentence.

<details>
<summary>💡 Solution</summary>

```python
sentence = "the quick brown fox jumps over the lazy dog the fox"
words = sentence.lower().split()

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)
# {'the': 3, 'quick': 1, 'brown': 1, 'fox': 2, ...}
```

</details>

### Exercise 3: List Filtering

Given a list of numbers, create a new list with only the even numbers squared.

<details>
<summary>💡 Solution</summary>

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = [x ** 2 for x in numbers if x % 2 == 0]
print(result)  # [4, 16, 36, 64, 100]
```

</details>

---

## 📋 Quick Reference

### String Methods

```python
s = "hello world"
s.upper()        # "HELLO WORLD"
s.lower()        # "hello world"
s.title()        # "Hello World"
s.strip()        # Remove whitespace
s.split()        # ["hello", "world"]
s.replace("l", "L")  # "heLLo worLd"
s.startswith("h")    # True
s.endswith("d")      # True
"world" in s         # True
```

### F-strings (Formatted Strings)

```python
name = "Alice"
age = 25
pi = 3.14159

# Basic
f"Hello, {name}!"

# Expressions
f"Next year: {age + 1}"

# Formatting
f"Pi: {pi:.2f}"      # "Pi: 3.14"
f"Padded: {42:05d}"  # "Padded: 00042"
```

---

## ➡️ Next Steps

Congratulations! You've learned Python fundamentals! 🎉

**Continue to**: [Chapter 2: Python OOP](../02-Python-OOP/README.md)

---

<p align="center">
  <a href="../README.md">🏠 Back to Home</a> •
  <a href="../02-Python-OOP/README.md">Next Chapter ➡️</a>
</p>
