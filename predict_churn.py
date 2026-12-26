from catboost import CatBoostClassifier

# Create model object
model = CatBoostClassifier()

# Load trained model
model.load_model("Models/catboost_churn_model.cbm")

# Confirmation
print("CatBoost model loaded successfully!")

# New customer raw data

customer_data = {
    "gender": "Male",
    "SeniorCitizen": 0,
    "Partner": "No",
    "Dependents": "No",
    "tenure": 3,
    "PhoneService": "Yes",
    "MultipleLines": "Yes",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 95.0,
    "TotalCharges": 285.0
}


print(customer_data)

import pandas as pd

# Convert dictionary into DataFrame
customer_df = pd.DataFrame([customer_data])

# Display customer information
print(customer_df)

# Calculate additional services used by the customer

service_cols = [
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
]

customer_df["AdditionalServiceCount"] = (
    (customer_df[service_cols] == "Yes").sum(axis=1)
)

print(customer_df[["AdditionalServiceCount"]])

# Binary encoding

binary_mapping = {
    "gender": {"Female": 0, "Male": 1},
    "Partner": {"No": 0, "Yes": 1},
    "Dependents": {"No": 0, "Yes": 1},
    "PhoneService": {"No": 0, "Yes": 1},
    "PaperlessBilling": {"No": 0, "Yes": 1}
}

# Apply encoding to customer data
for col, mapping in binary_mapping.items():
    customer_df[col] = customer_df[col].map(mapping).astype("int64")

# Display encoded columns
print(customer_df[list(binary_mapping.keys())])

# Columns selected for One-Hot Encoding

nominal_cols = [
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaymentMethod"
]

# Display categorical columns
print(nominal_cols)

# Apply One-Hot Encoding

customer_encoded = pd.get_dummies(
    customer_df,
    columns=nominal_cols,
    dtype=int
)

# Display encoded customer data
print(customer_encoded)
print("Shape:", customer_encoded.shape)

import json

# Load the selected feature names
with open("Models/selected_features.json", "r") as file:
    selected_features = json.load(file)

# Arrange customer data according to model features
customer_encoded = customer_encoded.reindex(
    columns=selected_features,
    fill_value=0
)

# Display final customer data
print(customer_encoded)
print("Final Shape:", customer_encoded.shape)
print("Final Columns:", list(customer_encoded.columns))

# Step 5.5 - User-Friendly Prediction

def predict_customer_churn(customer_data):

    # Generate prediction
    prediction = model.predict(customer_data)

    # Calculate probability
    probability = model.predict_proba(customer_data)

    # Extract predicted class
    churn_prediction = prediction[0]

    # Extract churn probability
    churn_probability = probability[0][1] * 100

    # Display business-friendly results
    if churn_prediction == 1:
        print("Customer Churn Prediction: Yes")
    else:
        print("Customer Churn Prediction: No")

    print(f"Churn Probability: {churn_probability:.2f}%")


# Call the function
predict_customer_churn(customer_encoded)