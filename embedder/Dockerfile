FROM python:3.11-slim AS prod

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
 && rm -rf /var/lib/apt/lists/*

COPY embedder/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY embedder/ .

EXPOSE 8100

CMD ["uvicorn", "embedder.main:app", "--host", "0.0.0.0", "--port", "8100"]
