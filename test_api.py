import requests

url = "http://127.0.0.1:5000/api/predict"

test_cases = [
    {
        "name": "Case 1",
        "input": {"age": 25, "income": 900000, "cgpa": 9.0, "transaction_amount": 40000}
    },
    {
        "name": "Case 2",
        "input": {"age": 22, "income": 200000, "cgpa": 6.0, "transaction_amount": 5000}
    },
    {
        "name": "Case 3",
        "input": {"age": 24, "income": 500000, "cgpa": 9.6, "transaction_amount": 200000}
    }
]

for case in test_cases:
    print(f"\n🔹 {case['name']}")
    response = requests.post(url, json=case["input"])
    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
