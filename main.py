class Vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

toyota = Vehicle(180, 15000)
print("Toyota's max speed is:", toyota.max_speed)
print("Toyota's mileage is:", toyota.mileage)