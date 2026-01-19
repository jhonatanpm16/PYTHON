import airport

# Create flight
flight1 = airport.flight.Flight("MX123", "London", 200)
flight2 = airport.flight.Flight("MX456", "Germany", 150)

# Create passengers
passenger1 = airport.passenger.Passenger("Alice", "A123456")
passenger2 = airport.passenger.Passenger("Ana", "B654321")


# reserve flights
print(airport.reserve.reserve(flight1, passenger2))
print(airport.reserve.reserve(flight2, passenger1))

# Services
print(airport.security.verify_documents(passenger1))
print(airport.luggage.check_in_luggage(passenger1, 23))

# show passengers in flight
for passenger in flight1.passengers:
    print(f"- {passenger.name}, ({passenger.passport}), en vuelo: {flight1.code}")