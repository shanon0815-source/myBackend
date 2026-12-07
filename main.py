from fastapi import FastAPI
from fastapi.responses import PlainTextResponse


app = FastAPI(
    title="myBackend",
    description="myBackend API service",
    version="0.1.1",
)


@app.get("/", response_class=PlainTextResponse)
def home() -> str:
    return "hello"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
