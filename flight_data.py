class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, price, departure_city, departure_iataCode, departure_airport, arrival_city, arrival_iataCode, arrival_airport, departure_date, arrival_date, stops=0):
        self.price = price
        self.departure_city = departure_city
        self.departure_iataCode = departure_iataCode
        self.departure_airport = departure_airport
        self.arrival_city = arrival_city
        self.arrival_iataCode = arrival_iataCode
        self.arrival_airport = arrival_airport
        self.departure_date = departure_date
        self.arrival_date = arrival_date
        self.stops = stops


    def is_cheapest(self, target_price):
        return self.price < target_price
