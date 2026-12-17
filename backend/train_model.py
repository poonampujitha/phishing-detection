
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
import pickle
import os

print("Loading dataset...")

data = pd.read_csv("phishing.csv")

print("Dataset shape:", data.shape)
print("Columns:", data.columns.tolist())

X = data.drop(columns=["Index", "class"])
y = data["class"]

print("Number of features:", X.shape[1])

if X.shape[1] != 30:
    raise ValueError("Expected exactly 30 features!")

print("Training model...")

gbc = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=3
)

gbc.fit(X, y)

print("Model trained successfully!")

os.makedirs("pickle", exist_ok=True)

with open("pickle/model.pkl", "wb") as file:
    pickle.dump(gbc, file)

print("Model saved successfully!")
print("Model expects features:", gbc.n_features_in_)
