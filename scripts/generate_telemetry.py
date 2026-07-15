import pandas as pd
import numpy as np
import os

os.makedirs("raw_data/telemetry", exist_ok=True)
print("Generating Lou Air aircraft telemetry data...")

# Generate 50,000 rows of telemetry data
num_rows = 50000
data = {
    "aircraft_tail_number": [f"N{np.random.randint(100, 999)}LA" for _ in range(num_rows)],
    "flight_duration_minutes": np.random.randint(45, 300, num_rows),
    "avg_wind_resistance": np.random.uniform(0.8, 1.2, num_rows),
    "fuel_burn_rate_gal_per_min": np.random.uniform(10.0, 15.0, num_rows),
    "takeoff_weight_lbs": np.random.randint(100000, 180000, num_rows)
}

df = pd.DataFrame(data)
file_path = "raw_data/telemetry/aircraft_telemetry.parquet"
df.to_parquet(file_path, engine="pyarrow")

print(f"Success! Generated {num_rows} rows of telemetry data at {file_path}")
