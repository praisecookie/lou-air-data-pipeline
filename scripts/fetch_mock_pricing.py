import json
import random
import os
from datetime import datetime

os.makedirs("raw_data/pricing", exist_ok=True)
print("Simulating API call to Lou Air vendor pricing endpoints...")

vendors = ["SkyGas", "AeroFuel Inc.", "GlobalJet"]
airports = ["JFK", "LAX", "ORD", "DFW", "ATL"]
pricing_data = []

for vendor in vendors:
    for airport in airports:
        pricing_data.append({
            "retrieved_at": datetime.now().isoformat(),
            "vendor_name": vendor,
            "airport_code": airport,
            "price_per_gallon_usd": round(random.uniform(2.50, 3.10), 2),
            "contract_discount_pct": random.choice([0, 5, 10])
        })

file_path = "raw_data/pricing/vendor_pricing_today.json"
with open(file_path, "w") as f:
    json.dump(pricing_data, f, indent=4)

print(f"Success! Mock API payload saved to {file_path}")
