# load_model.py
import pickle

with open("best_model.pkl", "rb") as f:
    model = pickle.load(f)

FEATURE_ORDER = [
    "name",
    "userid",
    "age",
    "gender",
    "address",
    "govt id",
    "education level",
    "university name",
    "university tier",
    "CGPA",
    "Annual income",
    "applicant income",
    "existing loans(y/n)",
    "bank transactions(avg monthly)",
    "placement status",
    "expected salary",
    "cibil_score"
]

def preprocess_input(data: dict):
    return [data.get(col, 0) for col in FEATURE_ORDER]

def predict(data: dict):
    features = preprocess_input(data)
    return int(model.predict([features])[0])
