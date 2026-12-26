import requests
import os
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.sheety_endpoint = os.environ.get("SHEETY_ENDPOINT")
        self.sheety_bearer_token = os.environ.get("SHEETY_BEARER_TOKEN")
        self.headers = {
            "Authorization": f"Bearer {self.sheety_bearer_token}"
        }

    def get_data(self):
        response = requests.get(url=self.sheety_endpoint, headers=self.headers)
        response.raise_for_status()
        return response.json()