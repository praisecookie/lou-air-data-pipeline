import json
import random
import os
from datetime import datetime, timedelta

# Lou Air Configurations
VENDORS = ["SkyGas", "AeroFuel Inc.", "GlobalJet"]
AIRPORTS = ["JFK", "LAX", "ORD", "DFW", "ATL"]
START_DATE = datetime(2024, 1, 1)
DAYS = 730  # 2 years of daily data

# Ensure the raw data landing zone exists
os.makedirs("raw_data/fueling_logs", exist_ok=True)

print(
    f"Initializing Lou Air telemetry... Generating {DAYS} daily fueling logs.")

for i in range(DAYS):
    current_date = START_DATE + timedelta(days=i)
    date_str = current_date.strftime("%Y-%m-%d")

    daily_transactions = []
    # Simulate a busy airline: 50 to 200 fueling events per day
    num_transactions = random.randint(50, 200)

    for _ in range(num_transactions):
        vendor = random.choice(VENDORS)
        airport = random.choice(AIRPORTS)
        gallons = round(random.uniform(1000.0, 8000.0), 2)

        # Base prices fluctuate slightly per vendor
        base_price = {"SkyGas": 2.80, "AeroFuel Inc.": 2.75,
                      "GlobalJet": 2.90}[vendor]
        price_fluctuation = random.uniform(-0.15, 0.25)
        cost = round(gallons * (base_price + price_fluctuation), 2)

        # Simulate truck arrival delays (mostly on time, some late)
        delay_minutes = random.choice([0, 0, 0, 0, 5, 15, 45])

        transaction = {
            "transaction_id": f"TXN-{random.randint(100000, 999999)}",
            "date": date_str,
            "vendor": vendor,
            "airport_code": airport,
            "aircraft_tail_number": f"N{random.randint(100, 999)}LA",
            "gallons_fueled": gallons,
            "total_cost_usd": cost,
            "truck_arrival_delay_minutes": delay_minutes
        }
        daily_transactions.append(transaction)

    # Write the daily payload to our local 'Data Lake'
    file_path = f"raw_data/fueling_logs/fueling_{date_str}.json"
    with open(file_path, "w") as f:
        json.dump(daily_transactions, f, indent=4)

print("Generation complete! 730 JSON files successfully landed in raw_data/fueling_logs/.")
