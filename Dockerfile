# Dockerfile   

FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    tessract-ocr \
    libgl1 \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY backend/reqwuirements.txt /app/reqwuirements.txt
RUN pip install --no-chache-dir -r /app/reqwuirements.txt

COPY backend /app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
