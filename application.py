from flask import Flask, jsonify
from datetime import datetime

application = Flask(__name__)

@application.route("/")
def home():
    return "<h1>Blood Bank API is running</h1><p>Try /health or /donors</p>"

@application.route("/health")
def health():
    return jsonify(status="ok", time=datetime.utcnow().isoformat())

@application.route("/donors")
def donors():
    sample = [
        {"id": 1, "name": "Ravi", "blood_group": "O+"},
        {"id": 2, "name": "Priya", "blood_group": "A-"},
        {"id": 3, "name": "Arjun", "blood_group": "B+"},
    ]
    return jsonify(donors=sample, total=len(sample))

if __name__ == "__main__":
    application.run(debug=True)
