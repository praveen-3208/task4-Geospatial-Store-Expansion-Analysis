
import pandas as pd
import folium

# Load datasets
customers = pd.read_csv("customer_sales.csv")
stores = pd.read_csv("existing_stores.csv")

# Create map centered on the USA
m = folium.Map(
    location=[39.5, -98.35],
    zoom_start=4,
    tiles="CartoDB positron"
)

# Add existing store locations
for _, store in stores.iterrows():
    folium.Marker(
        location=[store["latitude"], store["longitude"]],
        popup=f'Store: {store["store_id"]}<br>City: {store["city"]}',
        tooltip=f'Existing Store - {store["city"]}',
        icon=folium.Icon(color="red", icon="shopping-cart")
    ).add_to(m)

# Add customer locations
for _, customer in customers.iterrows():
    folium.CircleMarker(
        location=[customer["latitude"], customer["longitude"]],
        radius=3,
        popup=f'Customer: {customer["customer_id"]}<br>'
              f'City: {customer["city"]}<br>'
              f'Sales: ${customer["sales"]}',
        color="blue",
        fill=True,
        fill_opacity=0.5
    ).add_to(m)

# Save interactive map
m.save("store_customer_map.html")

print("Store and customer map created!")
print("Open store_customer_map.html in your browser.")
