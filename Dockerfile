# Use a lightweight Python image compatible with ARM (for Raspberry Pi)
FROM python:3.11-slim

# Install system dependencies
# - poppler-utils: required by pdf2image
# - tesseract-ocr: OCR engine
# - tesseract-ocr-eng: English language pack (you can add others later)
RUN apt-get update && apt-get install -y \
    poppler-utils \
    tesseract-ocr \
    tesseract-ocr-eng \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Run the FastAPI server
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
