
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

# Load prepared dataset
data = pd.read_csv("datasets/model_ready_data.csv")

# Target column must contain actual attack labels
TARGET = "label"

if TARGET not in data.columns:
    raise ValueError("Attack label column is missing.")

# Separate features and target
X = data.drop(columns=[TARGET])
X = X.select_dtypes(include=["number"])
y = data[TARGET]

if X.empty:
    raise ValueError("No numerical features found.")

# Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Build Random Forest pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# Save model
joblib.dump(model, "random_forest_model.pkl")

print("Random Forest training completed!")
