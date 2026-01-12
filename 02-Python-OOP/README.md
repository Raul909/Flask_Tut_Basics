# 📙 Chapter 2: Python Object-Oriented Programming (OOP)

<p align="center">
  <img src="https://img.shields.io/badge/OOP-Classes%20%26%20Objects-blue?style=for-the-badge&logo=python" alt="OOP Badge"/>
</p>

> **🎯 Goal:** Understand Object-Oriented Programming - the paradigm that powers most modern software, including Flask applications.

---

## 📋 Table of Contents

- [What is OOP?](#-what-is-oop)
- [Classes and Objects](#-classes-and-objects)
- [Encapsulation](#-encapsulation)
- [Inheritance](#-inheritance)
- [Polymorphism](#-polymorphism)
- [Abstraction](#-abstraction)
- [Magic Methods](#-magic-methods)
- [Practice Exercises](#-practice-exercises)

---

## 🤔 What is OOP?

**Object-Oriented Programming** is a programming paradigm based on the concept of "objects" that contain:

- **Data** (attributes/properties)
- **Code** (methods/functions)

### Why Use OOP?

| Benefit | Description |
|---------|-------------|
| 🧩 **Modularity** | Break code into reusable pieces |
| 🔒 **Encapsulation** | Hide internal details, expose only what's needed |
| 🔄 **Reusability** | Inherit from existing classes |
| 🎭 **Flexibility** | Same interface, different behaviors |

### The Four Pillars of OOP

```mermaid
flowchart LR
    OOP[🏛️ OOP] --> E[🔒 Encapsulation]
    OOP --> I[🔄 Inheritance]
    OOP --> P[🎭 Polymorphism]
    OOP --> A[🎨 Abstraction]
    
    style OOP fill:#306998,color:#fff
    style E fill:#4B8BBE,color:#fff
    style I fill:#4B8BBE,color:#fff
    style P fill:#4B8BBE,color:#fff
    style A fill:#4B8BBE,color:#fff
```

---

## 🏗️ Classes and Objects

### The Basics

- **Class**: A blueprint/template for creating objects
- **Object**: An instance of a class

Think of it like this:

- **Class** = Cookie cutter 🍪
- **Object** = Actual cookie made from the cutter

### Creating a Class

```python
class Dog:
    # Class Attribute (shared by ALL instances)
    species = "Canis familiaris"
    
    # Constructor / Initializer
    def __init__(self, name, age):
        # Instance Attributes (unique to each instance)
        self.name = name
        self.age = age
    
    # Instance Method
    def bark(self):
        return f"{self.name} says Woof!"
    
    # Another instance method
    def description(self):
        return f"{self.name} is {self.age} years old"
```

### Creating Objects (Instances)

```python
# Create dog objects
buddy = Dog("Buddy", 9)
miles = Dog("Miles", 4)

# Access attributes
print(buddy.name)       # "Buddy"
print(miles.age)        # 4
print(buddy.species)    # "Canis familiaris" (class attribute)

# Call methods
print(buddy.bark())         # "Buddy says Woof!"
print(miles.description())  # "Miles is 4 years old"
```

### The `self` Parameter

`self` refers to the current instance of the class. It's automatically passed when you call a method.

```python
# When you write:
buddy.bark()

# Python actually does:
Dog.bark(buddy)  # 'self' becomes 'buddy'
```

### Class vs Instance Attributes

```python
class Counter:
    count = 0  # Class attribute (shared!)
    
    def __init__(self, name):
        self.name = name  # Instance attribute (unique)
        Counter.count += 1  # Increment class attribute

c1 = Counter("First")
c2 = Counter("Second")

print(c1.name)  # "First" (instance)
print(c2.name)  # "Second" (instance)
print(Counter.count)  # 2 (class - shared by all!)
```

---

## 🔒 Encapsulation

Encapsulation is the bundling of data and methods that work on that data within a single unit (class), and **restricting direct access** to some components.

### Access Modifiers

| Prefix | Access Level | Description |
|--------|--------------|-------------|
| (none) | Public | Accessible from anywhere |
| `_` | Protected | Convention: internal use, accessible in subclasses |
| `__` | Private | Name-mangled, cannot be accessed directly outside class |

```python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner           # Public
        self._account_type = "Checking"  # Protected (convention)
        self.__balance = balance     # Private
    
    # Getter - controlled access to private data
    def get_balance(self):
        return self.__balance
    
    # Setter - controlled modification with validation
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False
```

```python
account = BankAccount("Alice", 1000)

# ✅ Public access
print(account.owner)  # "Alice"

# ⚠️ Protected (works, but convention says don't)
print(account._account_type)  # "Checking"

# ❌ Private (raises AttributeError!)
# print(account.__balance)  # Error!

# ✅ Use the getter
print(account.get_balance())  # 1000

# ✅ Use methods for controlled access
account.deposit(500)
print(account.get_balance())  # 1500
```

### Property Decorators (Pythonic Way)

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        """Getter for radius"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """Setter with validation"""
        if value < 0:
            raise ValueError("Radius cannot be negative!")
        self._radius = value
    
    @property
    def area(self):
        """Computed property (read-only)"""
        return 3.14159 * self._radius ** 2

# Usage
c = Circle(5)
print(c.radius)  # 5 (uses getter)
print(c.area)    # 78.53975 (computed!)

c.radius = 10    # Uses setter
print(c.area)    # 314.159

# c.radius = -5  # Raises ValueError!
```

---

## 🔄 Inheritance

Inheritance allows a class (**child/derived**) to inherit attributes and methods from another class (**parent/base**).

```mermaid
classDiagram
    Animal <|-- Dog
    Animal <|-- Cat
    Animal <|-- Bird
    
    class Animal {
        +name: str
        +age: int
        +eat()
        +sleep()
    }
    
    class Dog {
        +breed: str
        +bark()
    }
    
    class Cat {
        +color: str
        +meow()
    }
    
    class Bird {
        +wingspan: float
        +fly()
    }
```

### Basic Inheritance

```python
# Parent/Base class
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"


# Child/Derived class
class Dog(Animal):  # Inherits from Animal
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # Call parent's __init__
        self.breed = breed  # Additional attribute
    
    def bark(self):  # Additional method
        return f"{self.name} says Woof!"


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color
    
    def meow(self):
        return f"{self.name} says Meow!"
```

```python
# Usage
buddy = Dog("Buddy", 5, "Golden Retriever")
whiskers = Cat("Whiskers", 3, "Orange")

# Inherited methods work!
print(buddy.eat())    # "Buddy is eating"
print(whiskers.sleep())  # "Whiskers is sleeping"

# Class-specific methods
print(buddy.bark())    # "Buddy says Woof!"
print(whiskers.meow()) # "Whiskers says Meow!"

# Check inheritance
print(isinstance(buddy, Dog))     # True
print(isinstance(buddy, Animal))  # True
print(isinstance(buddy, Cat))     # False
```

### The `super()` Function

`super()` returns a temporary object that allows you to call parent class methods.

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        # Call Rectangle's __init__ with same value for width and height
        super().__init__(side, side)
```

### Multiple Inheritance

Python supports inheriting from multiple classes (use with caution!):

```python
class Flyer:
    def fly(self):
        return "Flying!"

class Swimmer:
    def swim(self):
        return "Swimming!"

class Duck(Flyer, Swimmer):
    def quack(self):
        return "Quack!"

donald = Duck()
print(donald.fly())   # "Flying!"
print(donald.swim())  # "Swimming!"
print(donald.quack()) # "Quack!"
```

---

## 🎭 Polymorphism

Polymorphism means "many forms" - the same method name can behave differently for different classes.

### Method Overriding

```python
class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):  # Override parent method
        return "Woof!"

class Cat(Animal):
    def speak(self):  # Override parent method
        return "Meow!"

class Duck(Animal):
    def speak(self):
        return "Quack!"

# Polymorphism in action
animals = [Dog(), Cat(), Duck()]

for animal in animals:
    print(animal.speak())  # Different output for each!
# Output:
# Woof!
# Meow!
# Quack!
```

### Duck Typing

> "If it walks like a duck and quacks like a duck, it's a duck."

Python doesn't care about the actual type - only that the object has the required method:

```python
class Duck:
    def fly(self):
        print("Duck flying")

class Airplane:
    def fly(self):
        print("Airplane flying")

class Rocket:
    def fly(self):
        print("Rocket flying")

# All can "fly" - Python doesn't care about the type!
def launch(flying_thing):
    flying_thing.fly()

launch(Duck())      # "Duck flying"
launch(Airplane())  # "Airplane flying"
launch(Rocket())    # "Rocket flying"
```

---

## 🎨 Abstraction

Abstraction means hiding complex implementation details and showing only the necessary features. Python uses **Abstract Base Classes (ABC)** for this.

```python
from abc import ABC, abstractmethod

class Shape(ABC):  # Abstract base class
    
    @abstractmethod
    def area(self):
        """Every shape MUST implement this"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Every shape MUST implement this"""
        pass
    
    # Regular method (inherited as-is)
    def describe(self):
        return f"A shape with area {self.area()}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
```

```python
# ❌ Cannot instantiate abstract class!
# shape = Shape()  # TypeError!

# ✅ Can instantiate concrete classes
circle = Circle(5)
rect = Rectangle(4, 6)

print(circle.area())       # 78.53975
print(rect.perimeter())    # 20
print(circle.describe())   # "A shape with area 78.53975"
```

---

## ✨ Magic Methods

Magic methods (dunder methods) have double underscores and allow you to customize class behavior.

### Common Magic Methods

| Method | Purpose | Example |
|--------|---------|---------|
| `__init__` | Constructor | `obj = MyClass()` |
| `__str__` | Human-readable string | `print(obj)` |
| `__repr__` | Developer string | `repr(obj)` |
| `__len__` | Length | `len(obj)` |
| `__add__` | Addition operator | `obj1 + obj2` |
| `__eq__` | Equality | `obj1 == obj2` |
| `__lt__` | Less than | `obj1 < obj2` |
| `__getitem__` | Indexing | `obj[key]` |
| `__contains__` | Membership | `item in obj` |

### Example: Custom Vector Class

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __str__(self):
        return f"({self.x}, {self.y})"
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5
```

```python
v1 = Vector(2, 4)
v2 = Vector(3, 1)

print(v1)           # "(2, 4)"
print(repr(v1))     # "Vector(2, 4)"

print(v1 + v2)      # "(5, 5)"
print(v1 - v2)      # "(-1, 3)"
print(v1 * 3)       # "(6, 12)"

print(v1 == Vector(2, 4))  # True
print(abs(v1))      # 4.47... (magnitude)
```

### `__str__` vs `__repr__`

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def __repr__(self):
        # For developers - unambiguous, could recreate object
        return f"Book('{self.title}', '{self.author}')"
    
    def __str__(self):
        # For users - readable, friendly
        return f"'{self.title}' by {self.author}"

book = Book("1984", "George Orwell")
print(str(book))   # "'1984' by George Orwell"
print(repr(book))  # "Book('1984', 'George Orwell')"
```

---

## 📝 Practice Exercises

### Exercise 1: Employee Class

Create an `Employee` class with name, salary, and a method to give a raise.

<details>
<summary>💡 Solution</summary>

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def give_raise(self, amount):
        self.salary += amount
        return self.salary
    
    def __str__(self):
        return f"{self.name}: ${self.salary:,.2f}"

emp = Employee("Alice", 50000)
print(emp)  # "Alice: $50,000.00"
emp.give_raise(5000)
print(emp)  # "Alice: $55,000.00"
```

</details>

### Exercise 2: Inheritance - Vehicles

Create a `Vehicle` base class and `Car`, `Motorcycle` subclasses.

<details>
<summary>💡 Solution</summary>

```python
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def start(self):
        return f"{self.brand} {self.model} is starting"

class Car(Vehicle):
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors
    
    def honk(self):
        return "Beep beep!"

class Motorcycle(Vehicle):
    def __init__(self, brand, model, year, engine_cc):
        super().__init__(brand, model, year)
        self.engine_cc = engine_cc
    
    def wheelie(self):
        return "Doing a wheelie!"

car = Car("Toyota", "Camry", 2023, 4)
bike = Motorcycle("Harley", "Sportster", 2022, 883)

print(car.start())    # "Toyota Camry is starting"
print(car.honk())     # "Beep beep!"
print(bike.wheelie()) # "Doing a wheelie!"
```

</details>

### Exercise 3: Magic Methods - Fraction Class

Create a `Fraction` class that supports addition and comparison.

<details>
<summary>💡 Solution</summary>

```python
from math import gcd

class Fraction:
    def __init__(self, numerator, denominator):
        common = gcd(numerator, denominator)
        self.num = numerator // common
        self.den = denominator // common
    
    def __str__(self):
        return f"{self.num}/{self.den}"
    
    def __add__(self, other):
        new_num = self.num * other.den + other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)
    
    def __eq__(self, other):
        return self.num == other.num and self.den == other.den
    
    def __lt__(self, other):
        return self.num * other.den < other.num * self.den

f1 = Fraction(1, 2)
f2 = Fraction(1, 4)
print(f1 + f2)  # "3/4"
print(f1 > f2)  # True
```

</details>

---

## 🎯 OOP Summary

```mermaid
mindmap
  root((OOP))
    Classes & Objects
      Blueprint vs Instance
      __init__ constructor
      self reference
    Encapsulation
      Public
      Protected _
      Private __
      Properties
    Inheritance
      Parent/Child
      super()
      Multiple inheritance
    Polymorphism
      Method overriding
      Duck typing
    Abstraction
      ABC module
      @abstractmethod
    Magic Methods
      __str__, __repr__
      __add__, __eq__
      __len__, __getitem__
```

---

## ➡️ Next Steps

You now understand OOP - the foundation for Flask classes and structures! 🎉

**Continue to**: [Chapter 3: Flask Basics](../03-Flask-Basics/README.md)

---

<p align="center">
  <a href="../01-Python-Fundamentals/README.md">⬅️ Previous</a> •
  <a href="../README.md">🏠 Home</a> •
  <a href="../03-Flask-Basics/README.md">Next ➡️</a>
</p>
