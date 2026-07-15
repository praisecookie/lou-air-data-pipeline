import pandas as pd
import random
import os
from datetime import datetime, timedelta

os.makedirs("raw_data/flight_data", exist_ok=True)
print("Generating Lou Air flight schedules and delays...")

airports = ["JFK", "LAX", "ORD", "DFW", "ATL"]
start_date = datetime(2024, 1, 1)
days = 730

flight_data = []

for i in range(days):
    current_date = start_date + timedelta(days=i)
    date_str = current_date.strftime("%Y-%m-%d")

    # Simulate roughly 50-80 flights a day
    num_flights = random.randint(50, 80)

    for _ in range(num_flights):
        # Pick two different airports for origin and destination
        origin, dest = random.sample(airports, 2)

        # Ensure these tail numbers match our fuel data pool!
        tail_num = f"N{random.randint(100, 999)}LA"

        # Simulate delays (mostly on time, some severe delays)
        dep_delay = random.choice([0, 0, 0, -5, 10, 25, 45, 90])
        arr_delay = dep_delay + random.randint(-15, 20)

        flight_data.append({
            "FlightDate": date_str,
            "Reporting_Airline": "LA",  # Lou Air
            "Tail_Number": tail_num,
            "Origin": origin,
            "Dest": dest,
            "DepDelay": dep_delay,
            "ArrDelay": arr_delay
        })

df = pd.DataFrame(flight_data)
file_path = "raw_data/flight_data/bts_flight_data.csv"
df.to_csv(file_path, index=False)

print(f"Success! {len(df)} flight records saved to {file_path}")
