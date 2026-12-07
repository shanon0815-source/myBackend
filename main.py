from fastapi import FastAPI


app = FastAPI(title="workspace1")


@app.get("/")
def status() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
