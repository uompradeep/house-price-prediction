import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Loading the dataset
df = pd.read_csv("house_price_dataset_1000.csv")

print("Dataset loaded successfully")
print(df.head())

# Features of the dataset
X = df[
    [
        "house_size_sqft",
        "bedrooms",
        "bathrooms",
        "house_age_years",
        "distance_city_km",
        "has_garage"
    ]
]

# Prediction
y = df["price"]

# Spliting the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# The model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

# Training the model
model.fit(X_train, y_train)

# Testing the model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation")
print("-------------------------")
print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R2   : {r2:.4f}")

joblib.dump(model, "house_price_model.pkl")

print("\nModel saved as house_price_model.pkl")