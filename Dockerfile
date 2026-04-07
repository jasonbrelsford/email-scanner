# Dockerfile for Email Spam/Phishing Detection Service using Hugging Face Transformers
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir transformers torch flask flasgger




# Add a build arg to force no cache on COPY for each file
ARG CACHEBUST=1
RUN echo $CACHEBUST
COPY email_scanner.py /app/email_scanner.py
ARG CACHEBUST=1
RUN echo $CACHEBUST
COPY retrain_model.py /app/retrain_model.py
ARG CACHEBUST=1
RUN echo $CACHEBUST
COPY show_tokens.py /app/show_tokens.py
ARG CACHEBUST=1
RUN echo $CACHEBUST
COPY clean_jsonl.py /app/clean_jsonl.py

# Mount /app/data and /app/logs for persistence (handled by docker-compose)

# Expose port for API (optional)
EXPOSE 5000

# Run the service
CMD ["python", "email_scanner.py"]
