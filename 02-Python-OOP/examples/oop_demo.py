"""
Python OOP - Example Code
Demonstrates Object-Oriented Programming concepts.

Usage: python oop_demo.py
"""

# ============================================
# 1. CLASSES AND OBJECTS
# ============================================
print("=" * 60)
print("1. CLASSES AND OBJECTS")
print("=" * 60)


class Dog:
    """A simple Dog class demonstrating basic OOP concepts."""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        """Constructor - called when creating a new Dog."""
        self.name = name  # Instance attribute
        self.age = age
    
    def bark(self):
        """Instance method."""
        return f"{self.name} says Woof!"
    
    def description(self):
        """Return a description of the dog."""
        return f"{self.name} is {self.age} years old"


# Creating objects
buddy = Dog("Buddy", 9)
miles = Dog("Miles", 4)

print(f"\n{buddy.name}: {buddy.bark()}")
print(f"{miles.name}: {miles.description()}")
print(f"Both are {Dog.species}")


# ============================================
# 2. ENCAPSULATION
# ============================================
print("\n" + "=" * 60)
print("2. ENCAPSULATION")
print("=" * 60)


class BankAccount:
    """Demonstrates encapsulation with public, protected, and private attributes."""
    
    def __init__(self, owner, balance):
        self.owner = owner           # Public
        self._account_type = "Checking"  # Protected (convention)
        self.__balance = balance     # Private
    
    def get_balance(self):
        """Getter for private balance."""
        return self.__balance
    
    def deposit(self, amount):
        """Deposit with validation."""
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        """Withdraw with validation."""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False


account = BankAccount("Alice", 1000)
print(f"\nOwner: {account.owner}")
print(f"Initial balance: ${account.get_balance()}")

account.deposit(500)
print(f"After $500 deposit: ${account.get_balance()}")

account.withdraw(200)
print(f"After $200 withdrawal: ${account.get_balance()}")


# ============================================
# 3. INHERITANCE
# ============================================
print("\n" + "=" * 60)
print("3. INHERITANCE")
print("=" * 60)


class Animal:
    """Base class for animals."""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"


class Cat(Animal):
    """Cat inherits from Animal."""
    
    def __init__(self, name, age, color):
        super().__init__(name, age)  # Call parent's __init__
        self.color = color
    
    def meow(self):
        return f"{self.name} says Meow!"


class Bird(Animal):
    """Bird inherits from Animal."""
    
    def __init__(self, name, age, wingspan):
        super().__init__(name, age)
        self.wingspan = wingspan
    
    def fly(self):
        return f"{self.name} is flying with {self.wingspan}cm wingspan!"


whiskers = Cat("Whiskers", 3, "Orange")
tweety = Bird("Tweety", 2, 25)

print(f"\n{whiskers.name} (Cat):")
print(f"  - {whiskers.eat()}")
print(f"  - {whiskers.meow()}")

print(f"\n{tweety.name} (Bird):")
print(f"  - {tweety.sleep()}")
print(f"  - {tweety.fly()}")


# ============================================
# 4. POLYMORPHISM
# ============================================
print("\n" + "=" * 60)
print("4. POLYMORPHISM")
print("=" * 60)


class Animal:
    def speak(self):
        return "Some sound"


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


class Duck(Animal):
    def speak(self):
        return "Quack!"


print("\nPolymorphism - same method, different behaviors:")
animals = [Dog(), Cat(), Duck()]

for animal in animals:
    print(f"  {animal.__class__.__name__}: {animal.speak()}")


# ============================================
# 5. ABSTRACTION
# ============================================
print("\n" + "=" * 60)
print("5. ABSTRACTION")
print("=" * 60)

from abc import ABC, abstractmethod


class Shape(ABC):
    """Abstract base class for shapes."""
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass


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


circle = Circle(5)
rect = Rectangle(4, 6)

print(f"\nCircle (radius=5):")
print(f"  Area: {circle.area():.2f}")
print(f"  Perimeter: {circle.perimeter():.2f}")

print(f"\nRectangle (4x6):")
print(f"  Area: {rect.area():.2f}")
print(f"  Perimeter: {rect.perimeter():.2f}")


# ============================================
# 6. MAGIC METHODS
# ============================================
print("\n" + "=" * 60)
print("6. MAGIC METHODS")
print("=" * 60)


class Vector:
    """2D Vector with custom operators."""
    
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


v1 = Vector(2, 4)
v2 = Vector(3, 1)

print(f"\nv1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 3 = {v1 * 3}")
print(f"|v1| = {abs(v1):.2f}")
print(f"v1 == Vector(2, 4): {v1 == Vector(2, 4)}")


# ============================================
# BONUS: COMPLETE EXAMPLE
# ============================================
print("\n" + "=" * 60)
print("BONUS: EMPLOYEE MANAGEMENT SYSTEM")
print("=" * 60)


class Employee:
    """Employee class with encapsulation and magic methods."""
    
    raise_amount = 1.04  # 4% annual raise (class attribute)
    
    def __init__(self, name, salary, department):
        self.name = name
        self._salary = salary
        self._department = department
    
    @property
    def salary(self):
        return self._salary
    
    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative!")
        self._salary = value
    
    def apply_raise(self):
        self._salary = int(self._salary * self.raise_amount)
    
    def __str__(self):
        return f"{self.name} ({self._department}): ${self._salary:,}"
    
    def __repr__(self):
        return f"Employee('{self.name}', {self._salary}, '{self._department}')"


class Manager(Employee):
    """Manager is an Employee with direct reports."""
    
    def __init__(self, name, salary, department, reports=None):
        super().__init__(name, salary, department)
        self.reports = reports if reports else []
    
    def add_report(self, employee):
        if employee not in self.reports:
            self.reports.append(employee)
    
    def __str__(self):
        base = super().__str__()
        return f"{base} - manages {len(self.reports)} employee(s)"


# Create employees
alice = Employee("Alice", 50000, "Engineering")
bob = Employee("Bob", 45000, "Engineering")
charlie = Manager("Charlie", 80000, "Engineering")

charlie.add_report(alice)
charlie.add_report(bob)

print("\nEmployees:")
print(f"  {alice}")
print(f"  {bob}")
print(f"  {charlie}")

alice.apply_raise()
print(f"\nAfter Alice's raise: {alice}")


print("\n" + "=" * 60)
print("OOP Demo Complete! 🎉")
print("=" * 60)
