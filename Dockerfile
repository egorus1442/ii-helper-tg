# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY bot.py .
COPY config.py .
COPY openrouter_client.py .
COPY query_classifier.py .

# Create directory for .env if needed
RUN mkdir -p /app/data

# Run the bot
CMD ["python", "bot.py"]

