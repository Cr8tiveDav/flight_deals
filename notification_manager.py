from twilio.rest import Client
import os

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.account_sid = os.environ["TWILIO_ACCOUNT_SID"]
        self.auth_token = os.environ["TWILIO_AUTH_TOKEN"]
        self.client = Client(self.account_sid, self.auth_token)
        self.twilio_number = os.environ["TWILIO_VIRTUAL_NUMBER"]
        self.my_number = os.environ["TWILIO_VERIFIED_NUMBER"]

    def send_notification(self, price, departure_city, departure_iataCode, arrival_city, arrival_iataCode, date_from, date_to):
        # Twilio free trial accounts restrict custom SMS bodies, so use a predefined template
        message = self.client.messages.create(
            to=self.my_number,
            from_=self.twilio_number,
            body="sms_appointment_reminders"
        )
        sms = (f"Low price alert! Only ${price} to fly from {departure_city}-{departure_iataCode} "
               f"to {arrival_city}-{arrival_iataCode} from {date_from} "
               f"to {date_to}"
               )
        print(sms)
        print(message.status)