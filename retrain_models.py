import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import mean_squared_error, accuracy_score
from imblearn.over_sampling import SMOTE

# ========== Step 1: Load dataset ==========
df = pd.read_csv("education_loan_cibil.csv")  # <-- change to your dataset filename

# Keep only the columns we actually need
features = ["age", "Annual income", "CGPA", "bank transactions(avg monthly)"]
target_cibil = "cibil_score"
target_loan = "loan_status"

X = df[features]
y_cibil = df[target_cibil]
y_loan = df[target_loan]

# ========== Step 2: Train CIBIL Score Model ==========
X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X, y_cibil, test_size=0.2, random_state=42)

cibil_model = LinearRegression()
cibil_model.fit(X_train_c, y_train_c)

# Evaluate
y_pred_c = cibil_model.predict(X_test_c)
print("CIBIL Model RMSE:", mean_squared_error(y_test_c, y_pred_c, squared=False))

# Save
joblib.dump(cibil_model, "cibil_model.pkl")


# ========== Step 3: Train Loan Status Model ==========
# Balance the dataset using SMOTE
X_train_l, X_test_l, y_train_l, y_test_l = train_test_split(X, y_loan, test_size=0.2, random_state=42)
smote = SMOTE(random_state=42)
X_train_l_bal, y_train_l_bal = smote.fit_resample(X_train_l, y_train_l)

loan_model = RandomForestClassifier(class_weight=None, random_state=42)
loan_model.fit(X_train_l_bal, y_train_l_bal)

# Evaluate
y_pred_l = loan_model.predict(X_test_l)
print("Loan Model Accuracy:", accuracy_score(y_test_l, y_pred_l))

# Save
joblib.dump(loan_model, "loan_model.pkl")

print("\n✅ Models retrained and saved as cibil_model.pkl and loan_model.pkl")
