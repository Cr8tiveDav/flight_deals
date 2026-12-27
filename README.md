# Flight Deal Finder

An automated Python flight deal tracker that reads destination IATA codes and target prices from a Google Sheet via **Sheety**, searches live one-way Google Flights fares via **SerpApi**, and triggers **Twilio SMS** alerts whenever a flight beats your target price.

---

## Architecture & Project Structure

```text
flight_deals/
├── main.py                  # Orchestrates fetching sheet targets, searching flights, and alerting
├── data_manager.py          # Sheety API client for reading flight price targets from Google Sheets
├── flight_search.py         # SerpApi (Google Flights) client & cheapest-flight selection
├── flight_data.py           # FlightData model + is_cheapest(target_price) comparison
├── notification_manager.py  # Twilio SMS notification sender
├── requirements.txt         # Pinned Python dependencies
├── .env.example             # Environment variable template
└── .env                     # Local secrets (gitignored)
```

---

## Prerequisites

- Python 3.12+ *(uses nested double quotes inside f-strings)*
- A Google Sheet connected to [Sheety](https://sheety.co/) (Bearer Auth enabled)
- A [SerpApi](https://serpapi.com/) API key (Google Flights engine)
- A [Twilio](https://www.twilio.com/) account with a virtual SMS number and a verified recipient number

---

## Setup

1. Clone the repository and create a virtual environment:
   ```bash
   git clone https://github.com/Cr8tiveDav/flight_deals.git
   cd flight_deals
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```

| Variable | Purpose |
| :--- | :--- |
| `SHEETY_ENDPOINT` | Sheety `GET` URL for your `flights` worksheet |
| `SHEETY_BEARER_TOKEN` | Bearer token configured in Sheety Authentication |
| `SERP_API_KEY` | API key for SerpApi Google Flights search |
| `TWILIO_ACCOUNT_SID` | Twilio Account SID |
| `TWILIO_AUTH_TOKEN` | Twilio Auth Token |
| `TWILIO_VIRTUAL_NUMBER` | Your Twilio sender phone number (E.164 format) |
| `TWILIO_VERIFIED_NUMBER` | Recipient phone number to receive deal alerts |

---

## Google Sheet Format (Sheety)

Create a worksheet named **`flights`** with at least these columns:

| City | IATA Code | Lowest Price |
| :--- | :--- | :--- |
| London | LHR | 800 |
| Paris | CDG | 850 |

Sheety exposes these keys as `city`, `iataCode`, and `lowestPrice`.

---

## Usage

1. Set your departure airport IATA code (`ORIGIN_CITY`, default `"LOS"`) in `main.py`.
2. Run the script:
   ```bash
   python main.py
   ```

### How It Works

1. `DataManager.get_data()` fetches all rows from your Google Sheet via Sheety.
2. For each destination, `FlightSearch.search_flight(ORIGIN_CITY, iataCode)` queries SerpApi's `google_flights` engine for today's one-way flights (`best_flights` + `other_flights`) and returns the cheapest option wrapped in `FlightData`.
3. `FlightData.is_cheapest(lowestPrice)` checks whether the lowest fare found is below your sheet's target price.
4. If cheaper, `NotificationManager.send_notification(...)` triggers a Twilio SMS alert and prints the full deal summary to the console.

> **Twilio Free Trial Note:** Twilio restricts custom SMS bodies on free trial accounts, so `notification_manager.py` sends a predefined Twilio template (`"sms_appointment_reminders"`) while printing the full formatted flight deal message to stdout.
