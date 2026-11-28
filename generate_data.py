
import csv
import random

random.seed(42)

# Simulated customer demand regions in the USA
regions = [
    {"city": "Los Angeles", "lat": 34.05, "lon": -118.24, "demand": 1.5},
    {"city": "Phoenix", "lat": 33.45, "lon": -112.07, "demand": 1.4},
    {"city": "Denver", "lat": 39.74, "lon": -104.99, "demand": 1.2},
    {"city": "Dallas", "lat": 32.78, "lon": -96.80, "demand": 1.6},
    {"city": "Austin", "lat": 30.27, "lon": -97.74, "demand": 1.8},
    {"city": "Chicago", "lat": 41.88, "lon": -87.63, "demand": 1.5},
    {"city": "Atlanta", "lat": 33.75, "lon": -84.39, "demand": 1.3},
    {"city": "New York", "lat": 40.71, "lon": -74.00, "demand": 1.7},
    {"city": "Seattle", "lat": 47.61, "lon": -122.33, "demand": 1.6},
    {"city": "Miami", "lat": 25.76, "lon": -80.19, "demand": 1.4},
]

# Existing store locations
stores = [
    ["S001", "Los Angeles", 34.05, -118.24],
    ["S002", "Phoenix", 33.45, -112.07],
    ["S003", "Dallas", 32.78, -96.80],
    ["S004", "Chicago", 41.88, -87.63],
    ["S005", "New York", 40.71, -74.00],
    ["S006", "Miami", 25.76, -80.19],
    ["S007", "Atlanta", 33.75, -84.39],
]

# Create existing store dataset
with open("existing_stores.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["store_id", "city", "latitude", "longitude"])
    writer.writerows(stores)

# Generate simulated customer sales records
with open("customer_sales.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "customer_id", "city", "latitude", "longitude",
        "sales", "demand_score"
    ])

    for i in range(1, 601):
        region = random.choice(regions)

        latitude = region["lat"] + random.gauss(0, 0.20)
        longitude = region["lon"] + random.gauss(0, 0.20)

        sales = round(random.uniform(50, 500) * region["demand"], 2)
        demand_score = round(random.uniform(1, 10) * region["demand"], 2)

        writer.writerow([
            f"C{i:04d}",
            region["city"],
            round(latitude, 5),
            round(longitude, 5),
            sales,
            demand_score
        ])

print("Dataset created successfully!")
print("Created: customer_sales.csv")
print("Created: existing_stores.csv")
print("Total customer records: 600")
print("Total existing stores: 7")
