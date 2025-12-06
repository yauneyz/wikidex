# embedder/src/embedder/main.py
import os
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

SERVICE_NAME = "embedder"

app = FastAPI()


@app.get("/", response_class=PlainTextResponse)
async def root():
    return f"Hello from {SERVICE_NAME}\n"


# Optional: running directly with `python -m embedder.main`
if __name__ == "__main__":
    import uvicorn

    host = os.getenv("EMBEDDER_HOST", "0.0.0.0")
    port = int(os.getenv("EMBEDDER_PORT", "8100"))

    uvicorn.run("embedder.main:app", host=host, port=port, reload=True)
