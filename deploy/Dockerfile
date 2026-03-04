# Base image for the agent orchestration service
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements (Assuming we had a requirements.txt, mocking the installation line)
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# For this demo, install essential packages inline
RUN pip install --no-cache-dir \
    aiohttp \
    chromadb \
    prometheus_client \
    presidio_analyzer \
    presidio_anonymizer \
    fastapi \
    uvicorn

# Download Presidio Spacy Model (Required for NLP)
RUN python -m spacy download en_core_web_lg

# Copy application source code
COPY src /app/src

# Expose API port
EXPOSE 8080

# Expose Prometheus metric port
EXPOSE 9090

# Default command to start the agent API (assuming we use something like uvicorn in a real app)
CMD ["python", "-m", "src.main"]
