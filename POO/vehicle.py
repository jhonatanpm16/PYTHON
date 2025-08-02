class Vehicle():
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
        self.is_available = True
    

    def sell(self):
        if self.is_available:
            self.is_available = False
            print(f'El vehiculo de la {self.brand} ha sido vendido')
        else:
            print(f'el vehiculo de la {self.brand} no esta disponible')
            
            
    def make_available(self):
            self.is_available = False
            print(f'el vehiculo de la marca {self.brand} esta disponible para la venta nuevamente')
            
        
class User():
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.purchased_vehicles = []
        
    def purchase_vehicle(self, vehicle):
        if vehicle.is_available:
            vehicle.sell()
            self.purchased_vehicles.append(vehicle)
        else:
            print(f'El vehiculo {vehicle.brand} no esta disponible')
        
    def vehicle_price(self):
        if self.vehicle.available:
            print(f'el precio del vehiculo {self.brand} es {self.price}')
        else:
            print(f'el precio del vehiculo {self.brand} no esta disponible')
            

class Car_dealership:
    def __init__(self):
        self.cars = []
        self.users = []
        
    def add_cars(self, car):
        self.cars.append(car)
        print(f'El vehiculo {car.brand} ha sido agregado')
    
    def register_user(self, user):
        self.users.append(user)
        print(f'el usuario {user.name} ha sido registrado')
        
    def show_available_cars(self):
        print('Vehiculos disponibles:')
        for car in self.cars:
            if car.is_available:
                print(f'Vehiculo: {car.brand}, Precio: {car.price}')

# Create instaces of vehicles
car1 = Vehicle('Toyota', 20000)
car2 = Vehicle('Honda', 25000)
car3 = Vehicle('Ford', 30000)

# Create instance of clients
client1 = User('Alice', 1)
client2 = User('Bob', 2)
client3 = User('Rian', 3)

# Create instance of car dealership
dealership = Car_dealership()
dealership.add_cars(car1)
dealership.add_cars(car2)
dealership.add_cars(car3)

# Register users
dealership.register_user(client1)
dealership.register_user(client2)
dealership.register_user(client3)

# show available cars
dealership.show_available_cars()

# User Purchase Vehicles
client1.purchase_vehicle(car2)
client1.purchase_vehicle(car3)

# show available cars
dealership.show_available_cars()

client1.purchase_vehicle(car2)

# show available cars
dealership.show_available_cars()