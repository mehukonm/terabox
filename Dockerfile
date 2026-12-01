# Root Dockerfile -> builds the telegram-bot/ folder (Railway / Render / Docker)
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends gcc libjpeg-dev zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

COPY telegram-bot/requirements.txt .
RUN pip install -r requirements.txt

COPY telegram-bot/ .

# Railway / Render / Heroku inject PORT automatically; 8080 is the local fallback
ENV PORT=8080
EXPOSE 8080
CMD ["python3", "bot.py"]
