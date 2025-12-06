# Embedder service

The embedder is a FastAPI application packaged as an isolated Python project managed with [uv](https://github.com/astral-sh/uv).

## Setup

```bash
cd embedder
uv sync  # creates .venv with FastAPI + uvicorn
```

## Local development

Once dependencies are synced you can start the service with reload support:

```bash
uv run uvicorn embedder.main:app --host 0.0.0.0 --port 8100 --reload
```

Environment variables

- `EMBEDDER_HOST` (default: `0.0.0.0`)
- `EMBEDDER_PORT` (default: `8100`)

`start-dev.sh` already calls the command above through `uv run`, so keeping the virtual environment up-to-date is the only manual step.

## Docker build

The Dockerfile uses uv to install the locked dependencies (`uv.lock`) directly into the image and installs the project itself in editable mode. Rebuild the container any time you change dependencies or source files:

```bash
docker build -t embedder -f embedder/Dockerfile .
```
