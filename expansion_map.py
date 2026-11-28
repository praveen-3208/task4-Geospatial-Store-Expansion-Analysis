
import pandas as pd
import folium
from folium.plugins import HeatMap

# Load datasets
customers = pd.read_csv("customer_sales.csv")
stores = pd.read_csv("existing_stores.csv")
opportunities = pd.read_csv("recommended_expansion_cities.csv")

# Calculate average geographic coordinates for each city
city_locations = customers.groupby("city").agg(
    latitude=("latitude", "mean"),
    longitude=("longitude", "mean")
).reset_index()

# Attach coordinates to expansion candidate cities
opportunities = opportunities.merge(
    city_locations,
    on="city",
    how="left"
)

# Create map
m = folium.Map(
    location=[39.5, -98.35],
    zoom_start=4,
    tiles=None
)

# Add Esri basemap
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles © Esri",
    name="Street Map",
    overlay=False,
    control=True
).add_to(m)

# Add customer demand heatmap
heat_data = customers[
    ["latitude", "longitude", "demand_score"]
].values.tolist()

HeatMap(
    heat_data,
    radius=25,
    blur=18,
    min_opacity=0.35,
    name="Customer Demand"
).add_to(m)

# Add existing stores as red markers
for _, store in stores.iterrows():
    folium.Marker(
        location=[store["latitude"], store["longitude"]],
        popup=(
            f'Existing Store<br>'
            f'ID: {store["store_id"]}<br>'
            f'City: {store["city"]}'
        ),
        tooltip=f'Existing Store: {store["city"]}',
        icon=folium.Icon(color="red", icon="shopping-cart")
    ).add_to(m)

# Add recommended expansion cities as green markers
for _, city in opportunities.iterrows():
    popup_text = (
        f'<b>Expansion Recommendation: {city["city"]}</b><br>'
        f'Customers: {city["customer_count"]}<br>'
        f'Total Sales: ${city["total_sales"]:,.2f}<br>'
        f'Total Demand: {city["total_demand"]:.2f}<br>'
        f'Priority: {city["expansion_priority"]}'
    )

    folium.Marker(
        location=[city["latitude"], city["longitude"]],
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=f'Recommended Location: {city["city"]}',
        icon=folium.Icon(color="green", icon="star")
    ).add_to(m)

# Add layer controls
folium.LayerControl().add_to(m)

# Save final map
m.save("expansion_opportunity_map.html")

print("Final expansion map created successfully!")
print("Existing stores:", len(stores))
print("Recommended locations:", len(opportunities))
print("Saved: expansion_opportunity_map.html")
