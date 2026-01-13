from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Applicant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    cibil_score = db.Column(db.Integer, nullable=False)
    loan_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default="Pending")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "cibil_score": self.cibil_score,
            "loan_amount": self.loan_amount,
            "status": self.status,
        }
