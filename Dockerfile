# Dockerfile for Email Spam/Phishing Detection Service using Hugging Face Transformers
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir transformers torch flask

# Copy service code
COPY email_scanner.py /app/email_scanner.py

# Expose port for API (optional)
EXPOSE 5000

# Run the service
CMD ["python", "email_scanner.py"]
