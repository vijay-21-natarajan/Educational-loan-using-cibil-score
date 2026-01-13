import React, { useState } from 'react';
import LoanForm from './components/LoanForm';
import Result from './components/Result';
import './styles/App.css';

const App = () => {
    const [result, setResult] = useState(null);

    const handleFormSubmit = async (formData) => {
        try {
            const response = await fetch('http://localhost:5000/api/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData),
            });

            if (!response.ok) throw new Error('Network response was not ok');

            const data = await response.json();
            setResult(data);
        } catch (error) {
            console.error('Error:', error);
            setResult({ error: 'Failed to fetch data from the backend' });
        }
    };

    return (
        <div className="app-wrapper">
            <div className="app-card">
                <h1 className="app-title">Education Loan Prediction System</h1>
                <LoanForm onSubmit={handleFormSubmit} />
                {result && <Result data={result} />}
            </div>
        </div>
    );
};

export default App;
