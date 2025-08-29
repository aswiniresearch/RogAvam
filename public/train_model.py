import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import pickle

# Load the dataset
df = pd.read_csv(r"C:\Users\USER\OneDrive\Desktop\live-doc-v1.0.0\live-doc-v1.0.0\public\heart.csv")

# Preprocess the data
# Handle missing values
df.fillna(df.mean(), inplace=True)

# Encode categorical variables if necessary
# Example: if 'sex' is categorical, encode it
# df['sex'] = df['sex'].map({'M': 1, 'F': 0})

# Separate features and target
X = df.drop('target', axis=1)
y = df['target']

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save the model and scaler
with open('model.pkl', 'wb') as model_file:
    pickle.dump(model, model_file)
with open('scaler.pkl', 'wb') as scaler_file:
    pickle.dump(scaler, scaler_file)
