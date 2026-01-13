import React from 'react';

const Result = ({ data }) => {
    if (data.error) {
        return <p className="error-text">{data.error}</p>;
    }

    return (
        <div className="result-card">
            <h2>Prediction Result</h2>
            <div className="result-item">
                <span>Predicted CIBIL Score</span>
                <strong>{data.predicted_cibil_score}</strong>
            </div>
            <div className="result-item">
                <span>Loan Status</span>
                <strong>{data.loan_status}</strong>
            </div>
        </div>
    );
};

export default Result;
