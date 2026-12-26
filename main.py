import json

#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager

ORIGIN_CITY = "LOS"

data_manager = DataManager()
flight_search = FlightSearch()
notification_manager = NotificationManager()

sheet_data = data_manager.get_data()

for flight in sheet_data["flights"]:
    cheapest_flight = flight_search.search_flight(ORIGIN_CITY, flight["iataCode"])
    if cheapest_flight is None:
        print(f"There is no flight with {flight["iataCode"]}. Skipping...")
        continue

    is_cheapest = cheapest_flight.is_cheapest(flight["lowestPrice"])
    if is_cheapest:
        notification_manager.send_notification(
            cheapest_flight.price,
            cheapest_flight.departure_city,
            cheapest_flight.departure_iataCode,
            cheapest_flight.arrival_city,
            cheapest_flight.arrival_iataCode,
            cheapest_flight.departure_date,
            cheapest_flight.arrival_date,
        )






