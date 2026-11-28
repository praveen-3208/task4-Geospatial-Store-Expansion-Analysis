import pandas as pd
import folium
from folium.plugins import HeatMap

# Load customer dataset
customers = pd.read_csv("customer_sales.csv")

# Create map using Esri basemap
m = folium.Map(
    location=[39.5, -98.35],
    zoom_start=4,
    tiles=None
)

# Add Esri map tiles
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles © Esri",
    name="Street Map",
    overlay=False,
    control=True
).add_to(m)

# Prepare demand heatmap data
heat_data = customers[
    ["latitude", "longitude", "demand_score"]
].values.tolist()

# Add heatmap
HeatMap(
    heat_data,
    radius=25,
    blur=18,
    min_opacity=0.4,
    name="Customer Demand Heatmap"
).add_to(m)

# Add city markers
city_locations = customers.groupby("city")[
    ["latitude", "longitude"]
].mean().reset_index()

for _, row in city_locations.iterrows():
    folium.Marker(
        location=[row["latitude"], row["longitude"]],
        tooltip=row["city"],
        popup=f"City: {row['city']}",
        icon=folium.Icon(color="blue", icon="info-sign")
    ).add_to(m)

# Add layer control
folium.LayerControl().add_to(m)

# Save map
m.save("customer_demand_heatmap.html")

print("Customer demand heatmap created successfully!")
print("Customer records mapped:", len(customers))
print("Cities mapped:", customers["city"].nunique())
print("Open customer_demand_heatmap.html in your browser.")