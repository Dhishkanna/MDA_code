import pandas as pd
import joblib

# Load model
model = joblib.load("nids_model.pkl")

# Example new network connection
new_data = pd.DataFrame([{
    "duration": 1,
    "protocol_type": 1,  # 0=tcp,1=udp,2=icmp (based on encoding)
    "src_bytes": 100,
    "dst_bytes": 200,
    "flag": 2             # 0=REJ,1=SF,2=S0 (example encoding)
}])

# Predict
prediction = model.predict(new_data)[0]
print("🚨 Prediction:", "Attack" if prediction == 0 else "Normal")
