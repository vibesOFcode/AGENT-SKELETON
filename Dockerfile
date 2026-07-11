FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    AGENT_HOST=0.0.0.0 \
    AGENT_PORT=8000

COPY requirements.txt ./
COPY requirements.dev.txt ./
RUN pip install --no-cache-dir -r requirements.dev.txt

COPY . .

EXPOSE 8000

ENTRYPOINT ["python", "src/main.py"]