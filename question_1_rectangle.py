
# Question 1: Rectangle
# In this exercise, we create a Rectangle class.
# The class has width and height attributes.
# We also calculate the area and perimeter of the rectangle.


# Define the Rectangle class
class Rectangle:

    # __init__ is called automatically when an object is created.
    # self refers to the current object.
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Calculate the area of the rectangle.
    # Area = width * height
    def area(self):
        return self.width * self.height

    # Calculate the perimeter of the rectangle.
    # Perimeter = 2 * (width + height)
    def perimeter(self):
        return 2 * (self.width + self.height)


# Create an object from the Rectangle class.
# Set width to 5 and height to 7.
rectangle = Rectangle(5, 7)

# Call the methods and display the results.
print("Area:", rectangle.area())
print("Perimeter:", rectangle.perimeter())


# Expected output:
# Area: 35
# Perimeter: 24
