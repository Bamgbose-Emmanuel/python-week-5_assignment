# Assignment 1: Design Your Own Class!

class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}.")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Battery Life: {self.battery_life} hours")
        
class Smartwatch(Smartphone):
    def __init__(self, brand, model, battery_life, strap_type):
        super().__init__(brand, model, battery_life)
        self.strap_type = strap_type

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Battery Life: {self.battery_life} hours, Strap: {self.strap_type}")

    def track_steps(self):
        print(f"{self.brand} {self.model} is tracking your steps.")

# Activity 2: Polymorphism Challenge!

class Vehicle:
    def move(self):
        print("Vehicle is moving.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚲")

# Example usage
if __name__ == "__main__":
    # Assignment 1
    phone = Smartphone("Samsung", "Galaxy S21", 24)
    watch = Smartwatch("Apple", "Watch Series 7", 18, "Silicone")
    phone.info()
    phone.call("123-456-7890")
    watch.info()
    watch.track_steps()

    # Activity 2
    vehicles = [Car(), Plane(), Bicycle()]
    for v in vehicles:
        v.move()