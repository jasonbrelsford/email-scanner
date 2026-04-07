# Dockerfile for Email Spam/Phishing Detection Service using Hugging Face Transformers
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir transformers torch flask flasgger


# Add a build arg to force no cache on COPY
ARG CACHEBUST=1
# Copy service code and utility scripts (will re-copy if CACHEBUST changes)
COPY email_scanner.py /app/email_scanner.py
COPY retrain_model.py /app/retrain_model.py
COPY show_tokens.py /app/show_tokens.py

# Expose port for API (optional)
EXPOSE 5000

# Run the service
CMD ["python", "email_scanner.py"]
