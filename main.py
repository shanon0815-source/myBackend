from fastapi import FastAPI


app = FastAPI(
    title="myBackend",
    description="myBackend API service",
    version="0.1.1",
)


@app.get("/")
def status() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
