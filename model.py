# Import libraries
import pandas as pd
import joblib

# Machine Learning libraries
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load dataset
data = pd.read_csv("car data.csv")

# Show first 5 rows
print(data.head())

# Show dataset information
print(data.info())

# Show missing values
print(data.isnull().sum())

# Create a new column Car_Age
current_year = 2025
data["Car_Age"] = current_year - data["Year"]

# Remove unnecessary columns
data.drop(["Car_Name", "Year"], axis=1, inplace=True)

# Convert text columns into numbers
data = pd.get_dummies(data, drop_first=True)

# Features
X = data.drop("Selling_Price", axis=1)

# Target
y = data["Selling_Price"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create Model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

# Train Model
model.fit(X_train, y_train)

# Save Model
joblib.dump(model, "model.pkl")

print("===================================")
print("MODEL TRAINED SUCCESSFULLY")
print("===================================")