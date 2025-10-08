# ==============================
# Week 5 Assignment: OOP in Python
# ==============================

# -------- Assignment 1: Design Your Own Class --------
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.__battery = battery  # Encapsulated/private variable

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def charge(self, amount):
        self.__battery += amount
        if self.__battery > 100:
            self.__battery = 100
        print(f"Battery is now {self.__battery}% 🔋")

    # Getter method for battery
    def get_battery(self):
        return self.__battery


# Inheritance example
class Smartwatch(Smartphone):
    def __init__(self, brand, model, battery, heart_rate):
        super().__init__(brand, model, battery)
        self.heart_rate = heart_rate

    def show_heart_rate(self):
        print(f"Heart rate is {self.heart_rate} bpm ❤️")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 50)
phone2 = Smartphone("Apple", "iPhone 14", 80)
watch1 = Smartwatch("Apple", "Watch Series 9", 70, 72)

# Test methods
phone1.make_call("0789123456")
phone2.charge(15)
watch1.make_call("0789876543")
watch1.show_heart_rate()


# -------- Assignment 2: Polymorphism Challenge --------
class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing ⛵")

# List of vehicles
vehicles = [Car(), Plane(), Boat()]

# Demonstrate polymorphism
print("\nPolymorphism Example:")
for vehicle in vehicles:
    vehicle.move()
