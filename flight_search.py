from dotenv import load_dotenv
import os
from datetime import datetime
import requests
from flight_data import FlightData
import json

load_dotenv()

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self.base_url = "https://serpapi.com/search"
        self.serp_api_key = os.environ.get("SERP_API_KEY")
        self.today = datetime.now()


    def search_flight(self, departure_id, arrival_id, currency="USD"):
        params = {
            "engine": "google_flights",
            "api_key": self.serp_api_key,
            "departure_id": departure_id,
            "arrival_id": arrival_id,
            "currency": currency,
            "deep_search": "true",
            "type": "2", # One-way
            "outbound_date": self.today.strftime("%Y-%m-%d")
        }
        response = requests.get(url=self.base_url, params=params)
        response.raise_for_status()
        data = response.json()

        all_flights = data.get("best_flights", []) + data.get("other_flights", [])
        if not all_flights:
            return None

        # Get the cheapest flight from the list of returned flights.
        cheapest_flight = all_flights[0]
        for flight in all_flights:
            if flight["price"] < cheapest_flight["price"]:
                cheapest_flight = flight

        # print(json.dumps(cheapest_flight, indent=2))
        airport = data["airports"][0]
        cheapest_data = FlightData(
            cheapest_flight["price"],
            airport["departure"][0]["city"],
            cheapest_flight["flights"][0]["departure_airport"]["id"],
            airport["departure"][0]["airport"]["name"],
            airport["arrival"][0]["city"],
            cheapest_flight["flights"][-1]["arrival_airport"]["id"],
            airport["arrival"][0]["airport"]["name"],
            cheapest_flight["flights"][0]["departure_airport"]["time"],
            cheapest_flight["flights"][-1]["arrival_airport"]["time"],
            len(cheapest_flight.get("layovers", []))
        )
        return cheapest_data