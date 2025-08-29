import folium
from folium import plugins

# Sample data with geographical coordinates
data = {
    'Latitude': [37.7749, 34.0522, 40.7128, 51.5074],
    'Longitude': [-122.4194, -118.2437, -74.0060, -0.1276],
    'City': ['San Francisco', 'Los Angeles', 'New York', 'London'],
    'Target': [1, 0, 1, 0]
}

geo_df = pd.DataFrame(data)

# Create a map
m = folium.Map(location=[20, 0], tiles="OpenStreetMap", zoom_start=2)

# Add points to the map
for index, row in geo_df.iterrows():
    folium.CircleMarker(
        [row['Latitude'], row['Longitude']],
        radius=10,
        popup=row['City'],
        color='blue' if row['Target'] == 1 else 'green',
        fill=True,
    ).add_to(m)

# Display the map
m.save('map.html')
