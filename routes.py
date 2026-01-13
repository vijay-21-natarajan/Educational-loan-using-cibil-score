from flask import Blueprint, request, jsonify
from models import db, Applicant

api = Blueprint("api", __name__)

# ---- Predict loan approval ----
@api.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    try:
        # Extract numeric fields safely
        cibil_score = float(data.get("cibil_score", 0))
        loan_amount = float(data.get("loan_amount", 0))
        age = int(data.get("age", 0))

        # Rule-based prediction
        prediction = 1 if cibil_score >= 650 else 0  # 1=Approved, 0=Rejected

        # Save applicant in DB (name optional)
        applicant = Applicant(
            name=data.get("name", "Unknown"),
            cibil_score=cibil_score,
            loan_amount=loan_amount,
            status="Approved" if prediction == 1 else "Rejected"
        )
        db.session.add(applicant)
        db.session.commit()

        return jsonify({
            "prediction": "Approved" if prediction == 1 else "Rejected",
            "applicant": applicant.serialize()
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---- Get all applicants ----
@api.route("/applicants", methods=["GET"])
def get_applicants():
    applicants = Applicant.query.all()
    return jsonify([a.serialize() for a in applicants]), 200
