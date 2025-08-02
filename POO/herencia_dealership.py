class Vehicle:
    def __init__(self, brand, model, price):
        #Encapsulación
        self.brand = brand
        self.model = model
        self.price = price
        self.is_available = True
        
    def sell(self):
        if self.is_available:
            self.is_available = False
            print(f'El vehiculo {self.brand}. Ha sido vendido')
        else:
            print(f'El vehiculo {self.brand}. No esta sido vendido')
            
    #Abstracción
    def check_available(self):
        return self.is_available
    
    #Abstracción
    def get_price(self):
        return self.price
    
    def start_engine(self):
        raise NotImplementedError('Este metodo debe ser implementado por la subclase')
    
    def stop_engine(self):
        raise NotImplementedError('Este metodo debe ser implementado por la subclase')
    
#Herencia
class Car(Vehicle):
        #Polimorfismo
        def start_engine(self):
            if not self.is_available:
                return f'El motor del coche {self.brand} esta en marcha'
            else:
                return f'El coche {self.brand} no esta disponible'
    #   Polimorfismo
        def stop_engine(self):
            if self.is_available:
                return f'El motor del coche {self.brand} se ha detenido'
            else:
                return f'El coche {self.brand} No esta disponible'
            
#Herencia
class Bike(Vehicle):
    #Polimorfismo
    def start_engine(self):
            if not self.is_available:
                return f'La bicicleta esta en marcha {self.brand} esta en marcha'
            else:
                return f'La bicicleta esta en marcha {self.brand} no esta disponible'
            
    #Polimorfismo
    def stop_engine(self):
            if self.is_available:
                return f'La bicicleta esta en marcha {self.brand} se ha detenido'
            else:
                return f'La bicicleta esta en marcha {self.brand} No esta disponible'
            
#Herencia
class Truck(Vehicle):
    #Polimorfismo
    def start_engine(self):
            if not self.is_available:
                return f'El motor del camión {self.brand} esta en marcha'
            else:
                return f'El camión {self.brand} no esta disponible'
            
    #Polimorfismo
    def stop_engine(self):
            if self.is_available:
                return f'El motor del camión {self.brand} se ha detenido'
            else:
                return f'El camión {self.brand} No esta disponible'
        
class Customer:
    def __init__(self, name):
        self.name= name
        self.purchased_vehicles = []
        
    def buy_vehicle(self, vehicle: Vehicle):
        if vehicle.check_available():
            vehicle.sell()
            self.purchased_vehicles.append(vehicle)
        else:
            print(f'Lo siento, {vehicle.brand} no esta disponible')
        
    def inquire_vehicle(self, vehicle: Vehicle):
        if vehicle.check_available():
            availability = 'Disponible'
        else:
            availability = 'No disponible'
        print(f'El {vehicle.brand} esta {availability} y cuesta {vehicle.get_price()}')
        
class Dealership:
    def __init__(self):
        self.inventory = []
        self.customers = []
        
    def add_vehicles(self, vehicles: Vehicle):
        self.inventory.append(vehicles)
        print(f'El {vehicles.brand} ha sido añadido al inventario')
        
    def register_customer(self, customer: Customer):
        self.customers.append(customer)
        print(f'El Cliente {customer.name} ha sido añadido')
        
    def show_available_vehicle(self):
        print('Vehicles disponibles en la tienda')
        for vehicle in self.inventory:
            if vehicle.check_available():
                print(f'- {vehicle.brand} por {vehicle.get_price()}')
        
car1 = Car('Porsche', '911', 100000)
car2 = Car('Tesla', 'Model S', 80000)
bike1 = Bike('Yamaha', 'MT-07', 7000)
bike2 = Bike('Honda', 'CBR500R', 7300)
bike3 = Bike('Kawasaki', 'Ninja 400', 5699)
truck1 = Truck('Volvo', 'FH16', 8000)

customer1 = Customer('Carlos')
customer2 = Customer('Melissa')

dealership =  Dealership()
dealership.add_vehicles(car1)
dealership.add_vehicles(car2)
dealership.add_vehicles(bike1)
dealership.add_vehicles(bike2)
dealership.add_vehicles(bike3)
dealership.add_vehicles(truck1)

#Mostrar vehiculos disponibles
dealership.show_available_vehicle()


#Cliente consultar un vehiculo
customer1.inquire_vehicle(car1)

#Cliente Comprar un vehiculo
customer1.buy_vehicle(car1)

#Mostrar vehiculos disponibles
dealership.show_available_vehicle()