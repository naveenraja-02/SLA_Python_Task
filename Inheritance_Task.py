class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_details(self):
        print("Brand : ",self.brand)
        print("Model : ", self.model)

class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, no_of_seats):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        self.no_of_seats = no_of_seats

    def display_details(self):
        print("Car Details")
        super().display_details()
        print("Fuel type : ",self.fuel_type)
        print("No of seats : ",self.no_of_seats)

class Bike(Vehicle):
    def __init__(self,brand, model, Engine_capacity, Mileage):
        super().__init__(brand, model)
        self.Engine_capacity = Engine_capacity
        self.Mileage = Mileage

    def display_details(self):
        print("Bike Details")
        super().display_details()
        print("Engine_capacity : ",self.Engine_capacity)
        print("Mileage : ",self.Mileage)

car = Car("Santro","Xking","Petrol", 5)
bike = Bike("Pulsar","NS160","160 CC",45)
car.display_details()
bike.display_details()


Output : 

Car Details
Brand :  Santro
Model :  Xking
Fuel type :  Petrol
No of seats :  5
Bike Details
Brand :  Pulsar
Model :  NS160
Engine_capacity :  160 CC
Mileage :  45
