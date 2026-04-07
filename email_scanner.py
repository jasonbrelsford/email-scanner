# email_scanner.py
"""
A simple Flask API that accepts email text and returns a spam/suspicious score using a Hugging Face model.
You can extend this to fetch emails from an inbox and scan them in batch.
"""
from flask import Flask, request, jsonify
import json
import os
import sys
from flasgger import Swagger
from transformers import pipeline


import logging
from logging.handlers import RotatingFileHandler

app = Flask(__name__)
swagger = Swagger(app)

# Set up logging to file (rotating, 1MB per file, keep 3 backups)
log_dir = "/app/logs"
os.makedirs(log_dir, exist_ok=True)
log_path = os.path.join(log_dir, "app.log")
handler = RotatingFileHandler(log_path, maxBytes=1_000_000, backupCount=3)
handler.setLevel(logging.INFO)
formatter = logging.Formatter('[%(asctime)s] %(levelname)s in %(module)s: %(message)s')
handler.setFormatter(formatter)
app.logger.addHandler(handler)
app.logger.setLevel(logging.INFO)


# Load a spam/phishing detection model from Hugging Face
# Example: 'mrm8488/bert-tiny-finetuned-sms-spam-detection' (for spam)
MODEL_PATH = os.environ.get("MODEL_PATH", "model")
LABELED_EMAILS_PATH = os.environ.get("LABELED_EMAILS_PATH", "labeled_emails.jsonl")

# Load model from MODEL_PATH if exists, else use default
if os.path.exists(MODEL_PATH):
    try:
        classifier = pipeline("text-classification", model=MODEL_PATH)
    except Exception as e:
        app.logger.error(f"Failed to load model from {MODEL_PATH}: {e}")
        classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-sms-spam-detection")
else:
    classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-sms-spam-detection")


@app.route("/scan", methods=["POST"])
def scan_email():
        """
        Scan email text for spam/ham.
        ---
        tags:
            - Email Scanner
        parameters:
            - name: body
                in: body
                required: true
                schema:
                    type: object
                    properties:
                        text:
                            type: string
                            example: "Congratulations! You have won a free iPhone. Click here to claim your prize."
        responses:
            200:
                description: Scan result
                schema:
                    type: object
                    properties:
                        label:
                            type: string
                        score:
                            type: number
        """
        try:
            data = request.get_json()
            email_text = data.get("text", "")
            if not email_text:
                return jsonify({"error": "No email text provided"}), 400
            result = classifier(email_text)[0]
            return jsonify({"label": result['label'], "score": float(result['score'])})
        except Exception as e:
            app.logger.exception(f"Error in /scan: {e}")
            return jsonify({"error": "Internal server error"}), 500

# --- New endpoint for collecting labeled emails ---

@app.route("/submit", methods=["POST"])
def submit_labeled_email():
        """
        Submit a labeled email for future model training.
        ---
        tags:
            - Email Scanner
        parameters:
            - name: body
                in: body
                required: true
                schema:
                    type: object
                    properties:
                        text:
                            type: string
                            example: "This is a test spam email."
                        label:
                            type: string
                            enum: [spam, ham]
                            example: "spam"
        responses:
            200:
                description: Submission result
                schema:
                    type: object
                    properties:
                        message:
                            type: string
        """
        try:
            data = request.get_json()
            email_text = data.get("text", "")
            label = data.get("label", "")
            if not email_text or not label:
                return jsonify({"error": "Both 'text' and 'label' are required."}), 400
            entry = {"text": email_text, "label": label}
            with open(LABELED_EMAILS_PATH, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
            return jsonify({"message": "Labeled email saved."}), 200
        except Exception as e:
            app.logger.exception(f"Error in /submit: {e}")
            return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
 