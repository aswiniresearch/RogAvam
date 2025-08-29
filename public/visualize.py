import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# Load the dataset
df = pd.read_csv(r"C:\Users\USER\OneDrive\Desktop\live-doc-v1.0.0\live-doc-v1.0.0\public\heart.csv")

# Scatter plot for age vs. cholesterol
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='age', y='chol', hue='target')
plt.title('Age vs. Cholesterol')
plt.show()

# Line plot for age vs. maximum heart rate
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x='age', y='thalach', hue='target')
plt.title('Age vs. Maximum Heart Rate')
plt.show()

# Bar plot for the distribution of chest pain type
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='cp', hue='target')
plt.title('Chest Pain Type Distribution')
plt.show()

# Bar plot for the distribution of number of major vessels colored by fluoroscopy
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='ca', hue='target')
plt.title('Number of Major Vessels Distribution')
plt.show()

# Pie chart for gender distribution
gender_counts = df['sex'].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(gender_counts, labels=['Male', 'Female'], autopct='%1.1f%%', startangle=140)
plt.title('Gender Distribution')
plt.show()

# Pie chart for target distribution
target_counts = df['target'].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(target_counts, labels=['No Heart Disease', 'Heart Disease'], autopct='%1.1f%%', startangle=140)
plt.title('Target Distribution')
plt.show()

# Sample data with geographical coordinates (if applicable)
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
