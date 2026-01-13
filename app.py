from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)

# Load trained models
with open("cibil_model.pkl", "rb") as f:
    cibil_model = pickle.load(f)

with open("loan_model.pkl", "rb") as f:
    loan_model = pickle.load(f)


@app.route("/")
def home():
    return jsonify({"message": "Backend is alive. Use /api endpoints."})


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        # Extract input fields (user does NOT provide CIBIL)
        age = data.get("age")
        income = data.get("income")
        cgpa = data.get("cgpa")
        transaction_amount = data.get("transaction_amount")

        # Step 1: Predict CIBIL Score
        cibil_input = np.array([[age, income, cgpa, transaction_amount]])
        predicted_cibil = cibil_model.predict(cibil_input)[0]

        # Clip CIBIL score to realistic range 300–900
        predicted_cibil = max(300, min(900, predicted_cibil))

        # Step 2: Predict Loan Status (with predicted CIBIL)
        loan_input = np.array([[age, income, cgpa, transaction_amount, predicted_cibil]])
        loan_status = loan_model.predict(loan_input)[0]

        # --- Rule override for demo ---
        if predicted_cibil >= 675:
            loan_status = 1   # Approved
        else:
            loan_status = 0   # Rejected

        status_label = "Approved" if loan_status == 1 else "Rejected"

        return jsonify({
            "predicted_cibil_score": round(float(predicted_cibil), 2),
            "loan_status": status_label
        })


    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
