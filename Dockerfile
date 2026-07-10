FROM python:3.12-slim

WORKDIR /app

# Install uv dependencies helper
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates && \
    rm -rf /var/lib/apt/lists/*

ADD https://astral.sh/uv/install.sh /uv-installer.sh
RUN sh /uv-installer.sh && rm /uv-installer.sh
ENV PATH="/root/.local/bin/:$PATH"

# Copy package config
COPY pyproject.toml uv.lock .python-version ./

# Sync dependencies using uv
RUN uv sync --frozen --no-dev

# Copy app code and migrations
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./

# Expose FastAPI default port
EXPOSE 8000

# Start uvicorn server via uv run
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
