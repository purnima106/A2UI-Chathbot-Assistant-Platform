FROM python:3.11-slim
WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/app /app/app

ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python", "app/main.py"]
