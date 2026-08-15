import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score


# Load dataset
data = pd.read_csv("dataset/heart.csv")

# Remove ID
data = data.drop(columns=["id"])

# Create binary target
# 0 = No heart disease
# 1 = Heart disease
data["target"] = (data["num"] > 0).astype(int)

# Remove original target
data = data.drop(columns=["num"])


# Numerical columns
numerical_columns = [
    "trestbps",
    "chol",
    "thalch",
    "oldpeak",
    "ca"
]

for column in numerical_columns:
    data[column] = data[column].fillna(data[column].median())


# Categorical columns
categorical_columns = [
    "sex",
    "dataset",
    "cp",
    "fbs",
    "restecg",
    "exang",
    "slope",
    "thal"
]

for column in categorical_columns:
    data[column] = data[column].fillna(data[column].mode()[0])


# Convert categorical data into numerical data
data = pd.get_dummies(
    data,
    columns=categorical_columns,
    drop_first=True
)


# Separate features and target
X = data.drop(columns=["target"])
y = data["target"]


# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# Scale features
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


# Create KNN model
model = KNeighborsClassifier(n_neighbors=5)

# Train model
model.fit(X_train_scaled, y_train)


# Test model
y_pred = model.predict(X_test_scaled)

accuracy = accuracy_score(y_test, y_pred)


# Save model
joblib.dump(model, "model.pkl")

# Save scaler
joblib.dump(scaler, "scaler.pkl")

# Save feature names
joblib.dump(X.columns.tolist(), "features.pkl")


print("KNN Model")
print("---------")
print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))
print(f"Accuracy: {accuracy * 100:.2f}%")

print("\nFiles saved successfully:")
print("model.pkl")
print("scaler.pkl")
print("features.pkl")