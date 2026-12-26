
# Question 3: Shape, Rectangle and Square
# In this exercise, we practice inheritance.
# Rectangle and Square inherit from the Shape class.
# Both subclasses have a calculate_area() method.


# Parent class
class Shape:

    # Initialize width and height.
    def __init__(self, width, height):
        self.width = width
        self.height = height


# Rectangle inherits from Shape.
class Rectangle(Shape):

    # Calculate the rectangle area.
    def calculate_area(self):
        return self.width * self.height


# Square inherits from Shape.
class Square(Shape):

    # A square has equal width and height.
    # super() calls the constructor of the parent class.
    def __init__(self, width):
        super().__init__(width, width)

    # Calculate the square area.
    def calculate_area(self):
        return self.width * self.height


# Create a Rectangle object.
# Width = 5, Height = 7.
rectangle = Rectangle(5, 7)

# Create a Square object.
# Width and height are both 4.
square = Square(4)

# Display the areas.
print("Rectangle Area:", rectangle.calculate_area())
print("Square Area:", square.calculate_area())


# Expected output:
# Rectangle Area: 35
# Square Area: 16
