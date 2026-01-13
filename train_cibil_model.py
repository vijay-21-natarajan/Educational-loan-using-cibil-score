#df = pd.read_csv("education_loan_cibil.csv")
# train_cibil_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("education_loan_cibil.csv")

# Features for CIBIL prediction
X = df[["age", "Annual income", "CGPA", "bank transactions(avg monthly)"]]
y = df["cibil_score"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
with open("cibil_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ CIBIL prediction model trained and saved as cibil_model.pkl")
