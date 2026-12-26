
# Question 4: Vehicle, OffRoadVehicle and SportsCar
# In this exercise, we practice inheritance.
# OffRoadVehicle and SportsCar inherit from Vehicle.
# Each subclass has its own additional attribute.


# Parent class
class Vehicle:

    # Initialize the common vehicle properties.
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year


# OffRoadVehicle inherits from Vehicle.
class OffRoadVehicle(Vehicle):

    # Initialize the vehicle properties and four-wheel-drive feature.
    def __init__(self, make, model, year, four_wheel_drive):

        # Call the parent class constructor.
        super().__init__(make, model, year)

        # Add an extra attribute for off-road vehicles.
        self.four_wheel_drive = four_wheel_drive


# SportsCar inherits from Vehicle.
class SportsCar(Vehicle):

    # Initialize the vehicle properties and maximum speed.
    def __init__(self, make, model, year, max_speed):

        # Call the parent class constructor.
        super().__init__(make, model, year)

        # Add an extra attribute for sports cars.
        self.max_speed = max_speed


# Create an OffRoadVehicle object.
suv = OffRoadVehicle("Toyota", "Land Cruiser", 2024, True)

# Create a SportsCar object.
sports_car = SportsCar("Ferrari", "488", 2023, 330)


# Display OffRoadVehicle information.
print("Off-Road Vehicle:")
print("Make:", suv.make)
print("Model:", suv.model)
print("Year:", suv.year)
print("Four Wheel Drive:", suv.four_wheel_drive)

print()

# Display SportsCar information.
print("Sports Car:")
print("Make:", sports_car.make)
print("Model:", sports_car.model)
print("Year:", sports_car.year)
print("Maximum Speed:", sports_car.max_speed, "km/h")


# Expected output:
# Off-Road Vehicle:
# Make: Toyota
# Model: Land Cruiser
# Year: 2024
# Four Wheel Drive: True
#
# Sports Car:
# Make: Ferrari
# Model: 488
# Year: 2023
# Maximum Speed: 330 km/h
