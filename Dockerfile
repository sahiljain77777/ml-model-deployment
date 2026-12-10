# 1. Base Python image
FROM python:3.10-slim

# 2. Set working directory
WORKDIR /app

# 3. Copy dependencies
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application and model
COPY main.py .
COPY model.pkl .

# 6. Expose application port
EXPOSE 8000

# 7. Start FastAPI server
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-10000}"]
