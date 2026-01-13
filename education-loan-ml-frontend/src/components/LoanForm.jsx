import React, { useState } from 'react';
import axios from 'axios';

const LoanForm = ({ onSubmit }) => {
    const [formData, setFormData] = useState({
        name: '',
        userid: '',
        age: '',
        gender: '',
        address: '',
        govtId: '',
        educationLevel: '',
        universityName: '',
        universityTier: '',
        cgpa: '',
        annualIncome: '',
        existingLoans: '',
        bankTransactions: '',
        placementStatus: '',
        expectedSalary: '',
    });

    const [result, setResult] = useState(null);
    const [error, setError] = useState('');

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData({ ...formData, [name]: value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setResult(null);

        const predictionData = {
            age: parseInt(formData.age),
            income: parseFloat(formData.annualIncome),
            cgpa: parseFloat(formData.cgpa),
            transaction_amount: parseFloat(formData.bankTransactions),
        };

        try {
            const response = await axios.post(
                'http://localhost:5000/api/predict',
                predictionData
            );
            setResult(response.data);
            onSubmit(predictionData);
        } catch (err) {
            setError(
                'Error: ' +
                    (err.response ? err.response.data.error : 'Something went wrong')
            );
        }
    };

    const handleBlockchainVerify = () => {
        alert('Blockchain verification logic will be implemented here.');
    };

    return (
        <div className="form-card">
            <h2 className="section-title">Applicant Details</h2>

            <form onSubmit={handleSubmit} className="form-grid">
                {[
                    ['name', 'Name'],
                    ['userid', 'User ID'],
                    ['age', 'Age'],
                    ['address', 'Address'],
                    ['govtId', 'Government ID'],
                    ['educationLevel', 'Education Level'],
                    ['universityName', 'University Name'],
                    ['universityTier', 'University Tier'],
                    ['cgpa', 'CGPA'],
                    ['annualIncome', 'Annual Income'],
                    ['bankTransactions', 'Avg Monthly Transactions'],
                    ['placementStatus', 'Placement Status'],
                    ['expectedSalary', 'Expected Salary'],
                ].map(([key, label]) => (
                    <div className="form-group" key={key}>
                        <label>{label}</label>
                        <input
                            type="text"
                            name={key}
                            value={formData[key]}
                            onChange={handleChange}
                            required
                        />
                    </div>
                ))}

                <div className="form-group">
                    <label>Gender</label>
                    <select name="gender" value={formData.gender} onChange={handleChange} required>
                        <option value="">Select</option>
                        <option>Male</option>
                        <option>Female</option>
                        <option>Other</option>
                    </select>
                </div>

                <div className="form-group">
                    <label>Existing Loans</label>
                    <select
                        name="existingLoans"
                        value={formData.existingLoans}
                        onChange={handleChange}
                        required
                    >
                        <option value="">Select</option>
                        <option>Yes</option>
                        <option>No</option>
                    </select>
                </div>

                <div className="button-group">
                    <button type="submit" className="primary-btn">
                        Predict Loan
                    </button>
                    {/*<button
                        type="button"
                        className="secondary-btn"
                        onClick={handleBlockchainVerify}
                    >
                        Verify via Blockchain
                    </button>
                    */}
                </div>
            </form>

            {error && <p className="error-text">{error}</p>}

            {result && (
                <div className="inline-result">
                    <h3>Prediction Summary</h3>
                    <p><strong>CIBIL Score:</strong> {result.predicted_cibil_score}</p>
                    <p><strong>Loan Status:</strong> {result.loan_status}</p>
                </div>
            )}
        </div>
    );
};

export default LoanForm;
