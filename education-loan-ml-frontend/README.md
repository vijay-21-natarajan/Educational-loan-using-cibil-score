# Education Loan ML Frontend

This project is a React application that serves as the frontend for the Education Loan Machine Learning backend. It allows users to input their details and receive predictions regarding their CIBIL score and loan status.

## Project Structure

```
education-loan-ml-frontend
├── public
│   ├── index.html         # Main HTML file
│   └── favicon.ico        # Favicon for the application
├── src
│   ├── components
│   │   ├── LoanForm.jsx   # Component for user input
│   │   └── Result.jsx     # Component for displaying results
│   ├── App.jsx            # Main application component
│   ├── index.js           # Entry point of the application
│   └── styles
│       └── App.css        # CSS styles for the application
├── package.json           # npm configuration file
├── .gitignore             # Git ignore file
└── README.md              # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd education-loan-ml-frontend
   ```

2. **Install dependencies:**
   ```
   npm install
   ```

3. **Run the application:**
   ```
   npm start
   ```

   This will start the development server and open the application in your default web browser.

## Usage

- Navigate to the application in your browser.
- Fill in the required fields in the loan form: age, income, CGPA, and transaction amount.
- Submit the form to receive predictions for your CIBIL score and loan status.

## Dependencies

- React
- Axios

## License

This project is licensed under the MIT License.