# # # # # 

# # # # class Vector:
# # # #     def __init__(self, x, y):
# # # #         self.x = x
# # # #         self.y = y

# # # #     # Operator overloading for +
# # # #     def __add__(self, other):
# # # #         return Vector(self.x + other.x, self.y + other.y)

# # # #     # To print the vector nicely
# # # #     def __str__(self):
# # # #         return f"Vector({self.x}, {self.y})"


# # # # # Test the class
# # # # v1 = Vector(3, 4)
# # # # v2 = Vector(5, 7)

# # # # result = v1 + v2   # Calls __add__

# # # # print("v1:", v1)
# # # # print("v2:", v2)
# # # # print("v1 + v2 =", result)


# # # class Book:
# # #     def __init__(self, title, author):
# # #         self.title = title
# # #         self.author = author

# # #     def __str__(self):
# # #         return f"Book: {self.title} by {self.author}"

# # #     def __len__(self):
# # #         return len(self.title)


# # # # Example usage:
# # # b1 = Book("The Great Gatsby", "F. Scott Fitzgerald")
# # # print(b1)            # Book: The Great Gatsby by F. Scott Fitzgerald
# # # print(len(b1))       # 16 (length of the title "The Great Gatsby")


# # class Employee:
# #     def __init__(self, name, salary):
# #         self.name = name
# #         self.salary = salary

# #     def __gt__(self, other):
# #         return self.salary > other.salary

# #     def __str__(self):
# #         return f"{self.name} (Salary: {self.salary})"


# # # Example usage
# # e1 = Employee("Ali", 50000)
# # e2 = Employee("Sara", 60000)

# # print(e1)      # Ali (Salary: 50000)
# # print(e2)      # Sara (Salary: 60000)

# # # Compare employees by salary
# # print(e1 > e2)  # False (Ali’s salary is less)
# # print(e2 > e1)  # True  (Sara’s salary is greater)


# # Base class
# class Vehicle:
#     def move(self):
#         print("Vehicle is moving")

# # Subclass Car (overrides move)
# class Car(Vehicle):
#     def move(self):
#         print("Car is driving on the road")

# # Subclass Bike (overrides move)
# class Bike(Vehicle):
#     def move(self):
#         print("Bike is riding on the street")

# # Function that accepts any Vehicle
# def start_journey(vehicle: Vehicle):
#     vehicle.move()   # Polymorphism in action


# # --- Test with Car and Bike ---
# car = Car()
# bike = Bike()

# start_journey(car)   # Car is driving on the road
# start_journey(bike)  # Bike is riding on the street


# Base class
class Shape:
    def draw(self):
        print("Drawing a generic shape")

# Subclass: Circle
class Circle(Shape):
    def draw(self):
        print("Drawing a Circle")

# Subclass: Rectangle
class Rectangle(Shape):
    def draw(self):
        print("Drawing a Rectangle")

# Subclass: Triangle
class Triangle(Shape):
    def draw(self):
        print("Drawing a Triangle")


# --- Test with a list of mixed shapes ---
shapes = [Circle(), Rectangle(), Triangle(), Circle()]

for shape in shapes:
    shape.draw()
