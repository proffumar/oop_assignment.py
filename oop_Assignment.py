# --------------------------
# Assignment 1: My Own Class
# --------------------------

# Parent class: Smartphone
class Smartphone:
    # Constructor: This runs when we create a new phone
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    # Method: make a call
    def call(self, number):
        return f"{self.model} is calling {number}..."
    
    # Method: charge the phone
    def charge(self):
        return f"{self.model} is charging. Battery at {self.battery}%"

# Child class: GamingPhone (inherits from Smartphone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        # Use super() to get attributes from Smartphone
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Extra method only GamingPhone has
    def play_game(self, game_name):
        return f"{self.model} is playing {game_name} with {self.cooling_system} cooling!"

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 85)
phone2 = GamingPhone("Asus", "ROG Phone 7", "512GB", 95, "Liquid Cooling")

# Try them out
print(phone1.call("+233 24 123 4567"))
print(phone1.charge())
print(phone2.play_game("PUBG"))
print(phone2.charge())



# --------------------------
# Activity 2: Polymorphism
# --------------------------

# Parent class: Vehicle
class Vehicle:
    def move(self):
        pass  # empty for now, child classes will define it

# Child class 1
class Car(Vehicle):
    def move(self):
        return "Driving "

# Child class 2
class Plane(Vehicle):
    def move(self):
        return "Flying "

# Child class 3
class Boat(Vehicle):
    def move(self):
        return "Sailing "

# Polymorphism in action:
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
