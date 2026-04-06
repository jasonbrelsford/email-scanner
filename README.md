# Email Scanner API

A simple Dockerized Flask API that detects spam or suspicious emails using a Hugging Face transformer model.

## Features
- REST API endpoint to scan email text for spam/phishing
- Uses a pre-trained BERT model for SMS/email spam detection
- Easy to run locally with Docker

## Requirements
- Docker (recommended)
- Or: Python 3.11+, pip, and the required packages (see Dockerfile)

## Quick Start (Docker)

1. **Build the Docker image:**
   ```sh
   docker build -t email-scanner .
   ```
2. **Run the container:**
   ```sh
   docker run --rm -p 5000:5000 email-scanner
   ```
3. **Test the API:**
    - **On Linux/macOS (using curl):**
       ```sh
       curl -X POST http://localhost:5000/scan \
          -H "Content-Type: application/json" \
          -d '{"text": "Congratulations! You have won a free iPhone. Click here to claim your prize."}'
       ```
    - **On Windows (PowerShell):**
       ```powershell
       Invoke-RestMethod -Uri http://localhost:5000/scan -Method Post -ContentType "application/json" -Body '{"text": "Congratulations! You have won a free iPhone. Click here to claim your prize."}'
       ```
    - Or use Postman to POST to `http://localhost:5000/scan` with JSON body `{ "text": "..." }`.

## API Usage

### POST /scan
- **Request Body:**
  ```json
  { "text": "Your email text here" }
  ```
- **Response:**
  ```json
  { "label": "LABEL_0", "score": 0.93 }
  ```
  - `label` is the predicted class (e.g., spam/ham)
  - `score` is the confidence (0-1)

## Model
- Uses: `mrm8488/bert-tiny-finetuned-sms-spam-detection` from Hugging Face
- You can swap the model in `email_scanner.py` for other text-classification models

## Development (without Docker)
1. Install Python 3.11+
2. Install dependencies:
   ```sh
   pip install transformers torch flask
   ```
3. Run the app:
   ```sh
   python email_scanner.py
   ```

## File Overview
- `email_scanner.py` — Flask API service
- `Dockerfile` — Container build instructions

## License
MIT or as specified by included models.
