# email_scanner.py
"""
A simple Flask API that accepts email text and returns a spam/suspicious score using a Hugging Face model.
You can extend this to fetch emails from an inbox and scan them in batch.
"""
from flask import Flask, request, jsonify
import json
import os
from transformers import pipeline

app = Flask(__name__)

# Load a spam/phishing detection model from Hugging Face
# Example: 'mrm8488/bert-tiny-finetuned-sms-spam-detection' (for spam)
classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-sms-spam-detection")

@app.route("/scan", methods=["POST"])
def scan_email():
    data = request.get_json()
    email_text = data.get("text", "")
    if not email_text:
        return jsonify({"error": "No email text provided"}), 400
    result = classifier(email_text)[0]
    return jsonify({"label": result['label'], "score": float(result['score'])})

# --- New endpoint for collecting labeled emails ---
@app.route("/submit", methods=["POST"])
def submit_labeled_email():
    data = request.get_json()
    email_text = data.get("text", "")
    label = data.get("label", "")
    if not email_text or not label:
        return jsonify({"error": "Both 'text' and 'label' are required."}), 400
    entry = {"text": email_text, "label": label}
    # Save to a JSONL file (one JSON object per line)
    file_path = "labeled_emails.jsonl"
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return jsonify({"message": "Labeled email saved."}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
 