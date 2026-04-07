import requests

url = "http://localhost:5000/submit"
data = {
    "text": "This is a test spam email.",
    "label": "spam"
}

try:
    response = requests.post(url, json=data)
    print("Status Code:", response.status_code)
    print("Response:", response.text)
except Exception as e:
    print("Error:", e)
