
# Email Scanner API

A Dockerized REST API for spam/ham email detection and data collection, using Hugging Face Transformers and Flask, with Swagger UI for interactive documentation.

---

## Features
- **/scan**: Classify email text as spam or ham.
- **/submit**: Submit labeled email data for future model training.
- **Swagger UI**: Interactive API docs at `/apidocs`.
- **Dockerized**: Easy to build, run, and update.

---

## Quick Start

### 1. Clone the Repository
```
git clone https://github.com/jasonbrelsford/email-scanner.git
cd email-scanner
```

### 2. Build the Docker Image (with cache busting)
```
docker build --build-arg CACHEBUST=$(date +%s) -t email-scanner .
```
Or with Docker Compose:
```
docker-compose build --build-arg CACHEBUST=$(date +%s)
```

### 3. Run the API
```
docker run --rm -p 5000:5000 email-scanner
```
Or with Docker Compose:
```
docker-compose up -d
```

### 4. Access the API
- **Swagger UI**: [http://localhost:5000/apidocs](http://localhost:5000/apidocs)
- **/scan endpoint**: POST JSON `{ "text": "..." }` to `http://localhost:5000/scan`
- **/submit endpoint**: POST JSON `{ "text": "...", "label": "spam"|"ham" }` to `http://localhost:5000/submit`

#### Example (PowerShell):
```
Invoke-RestMethod -Uri http://localhost:5000/scan -Method Post -ContentType "application/json" -Body '{"text": "Congratulations! You have won a free iPhone."}'
```

---

## Troubleshooting
- If you change code, rebuild with a new `CACHEBUST` value to force Docker to reload code files.
- Logs are written to `/app/logs/app.log` inside the container.
- If you get import errors, ensure `flask`, `flasgger`, and `transformers` are installed in the Docker image (handled by Dockerfile).

---

## Development
- Main API: `email_scanner.py`
- Add new endpoints or logic in this file.
- To update dependencies, edit `Dockerfile` and rebuild.

---

## API Reference

### /scan
- **POST** `/scan`
- **Body:** `{ "text": "..." }`
- **Response:** `{ "label": "spam"|"ham", "score": float }`

### /submit
- **POST** `/submit`
- **Body:** `{ "text": "...", "label": "spam"|"ham" }`
- **Response:** `{ "message": "Labeled email saved." }`

---

## Updating the Model
- Labeled emails are appended to a file (see code for path).
- Retrain the model using your own script or pipeline as needed.

---

## File Overview
- `email_scanner.py` — Flask API service
- `Dockerfile` — Container build instructions
- `logs/app.log` — Application logs (inside container)

---

## License
MIT
