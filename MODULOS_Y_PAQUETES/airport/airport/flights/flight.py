class Flight:
    def __init__(self, code, destination, capacity):
        self.code = code
        self.destination = destination
        self.capacity = capacity
        self.passengers = []
        
    
    def add_passenger(self, passenger):
        if len(self.passengers) < self.capacity:
            self.passengers.append(passenger)
            return f"Pasajero {passenger.name} agregado al vuelo {self.code}"
        else:
            return "Vuelo lleno"
        