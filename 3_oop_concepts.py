"""
Object-Oriented Programming in Python
This file covers OOP concepts frequently asked in interviews
"""

# Basic Class Definition
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self._mileage = 0  # Protected attribute
        
    def drive(self, miles):
        self._mileage += miles
        return f"Drove {miles} miles"
    
    def get_info(self):
        return f"{self.year} {self.make} {self.model} with {self._mileage} miles"

# Inheritance
class ElectricCar(Car):
    def __init__(self, make, model, year, battery_size):
        super().__init__(make, model, year)
        self.battery_size = battery_size
        self._charge_level = 100
    
    def charge(self):
        self._charge_level = 100
        return "Battery fully charged"
    
    # Method overriding
    def get_info(self):
        return f"{super().get_info()} | Battery: {self.battery_size}kWh, Charge: {self._charge_level}%"

# Multiple Inheritance
class Engine:
    def start(self):
        return "Engine started"
    
    def stop(self):
        return "Engine stopped"

class Radio:
    def play_music(self):
        return "Playing music"
    
    def stop_music(self):
        return "Music stopped"

class ModernCar(Car, Engine, Radio):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
    
    def all_features(self):
        return [
            self.start(),
            self.drive(10),
            self.play_music(),
            self.stop_music(),
            self.stop()
        ]

# Class Property and Static Method
class CarDealer:
    _total_cars = 0  # Class variable
    
    def __init__(self, name):
        self.name = name
        self.inventory = []
    
    def add_car(self, car):
        self.inventory.append(car)
        CarDealer._total_cars += 1
    
    @property
    def inventory_count(self):
        return len(self.inventory)
    
    @staticmethod
    def get_total_cars():
        return CarDealer._total_cars

# Example usage
if __name__ == "__main__":
    # Create basic car
    my_car = Car("Toyota", "Camry", 2022)
    print(my_car.get_info())
    print(my_car.drive(100))
    
    # Create electric car
    tesla = ElectricCar("Tesla", "Model 3", 2023, 75)
    print(tesla.get_info())
    print(tesla.charge())
    
    # Create modern car with multiple inheritance
    modern_car = ModernCar("Honda", "Accord", 2023)
    print("Modern car features:", modern_car.all_features())
    
    # Create car dealer
    dealer = CarDealer("ABC Motors")
    dealer.add_car(my_car)
    dealer.add_car(tesla)
    
    print(f"Dealer inventory count: {dealer.inventory_count}")
    print(f"Total cars in system: {CarDealer.get_total_cars()}")