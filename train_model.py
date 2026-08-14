import pandas as pd

# Load Dataset
data = pd.read_csv("data/Crop_recommendation.csv")

# Show first 5 rows
print(data.head())

# Shape of Dataset
print("\nShape of Dataset:")
print(data.shape)

# Column Names
print("\nColumns:")
print(data.columns)

# Dataset Information
print("\nInformation:")
print(data.info())

# Missing Values
print("\nMissing Values:")
print(data.isnull().sum())

# -----------------------------
# Features and Target
# -----------------------------

X = data.drop("label", axis=1)

y = data["label"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

# -----------------------------
# Train-Test Split
# -----------------------------

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape :", X_test.shape)

# -----------------------------
# Train Machine Learning Model
# -----------------------------

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)

print("\n✅ Model Trained Successfully!")
from sklearn.metrics import accuracy_score

# Prediction on test data
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy*100:.2f}%")

# -----------------------------
# Save Model
# -----------------------------

import pickle

with open("models/crop_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("✅ Model Saved Successfully!")
print("\nCrop Counts:")
print(data["label"].value_counts())
sample = [[20, 16, 10, 22, 92, 7.0, 110]]

print("\nPrediction:")
print(model.predict(sample))
print("\nBanana Samples:\n")
print(data[data["label"] == "banana"].head(10))