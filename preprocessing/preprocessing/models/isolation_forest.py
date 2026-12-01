
import pandas as pd
import joblib

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Load prepared dataset from preprocessing team
data = pd.read_csv("datasets/model_ready_data.csv")

# Select numerical features
X = data.select_dtypes(include=["number"])

if X.empty:
    raise ValueError("No numerical features found.")

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Build Isolation Forest model
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

# Train model
model.fit(X_scaled)

# Detect anomalies
data["anomaly"] = model.predict(X_scaled)

data["threat_status"] = data["anomaly"].map({
    1: "Normal",
    -1: "Suspicious"
})

# Save model
joblib.dump(model, "isolation_forest_model.pkl")
joblib.dump(scaler, "isolation_scaler.pkl")

# Save predictions
data.to_csv("isolation_forest_results.csv", index=False)

print(data["threat_status"].value_counts())
print("Isolation Forest training completed!")
