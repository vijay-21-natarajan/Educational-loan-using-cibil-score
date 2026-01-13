#df = pd.read_csv("education_loan_cibil.csv")
# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("education_loan_cibil.csv")

# Features for Loan prediction (use actual CIBIL score during training)
X = df[["age", "Annual income", "CGPA", "bank transactions(avg monthly)", "cibil_score"]]
y = df["loan_status"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save model
with open("loan_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Loan prediction model trained and saved as loan_model.pkl")
