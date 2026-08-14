FROM python:3.12-slim

WORKDIR /app

# Install system dependencies & Playwright dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY backend/pyproject.toml backend/README.md ./
RUN pip install hatchling && \
    pip install . && \
    playwright install-deps && \
    playwright install chromium

# Copy application code
COPY backend/app ./app
COPY backend/migrations ./migrations
COPY backend/alembic.ini ./

CMD ["celery", "-A", "app.workers.celery_app", "worker", "--loglevel=info"]
