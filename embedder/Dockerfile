FROM python:3.11-slim AS prod

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
 && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir uv==0.9.7

COPY embedder/pyproject.toml embedder/uv.lock ./
RUN UV_CACHE_DIR=/tmp/uv-cache uv pip sync uv.lock --system --no-cache \
 && rm -rf /tmp/uv-cache

COPY embedder/src ./src
RUN uv pip install --system --no-deps --editable .

EXPOSE 8100

CMD ["uvicorn", "embedder.main:app", "--host", "0.0.0.0", "--port", "8100"]
