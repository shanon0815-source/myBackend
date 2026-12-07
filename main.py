from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def read_root() -> dict[str, str]:
    return {"Hello": "World"}


@app.get("/echo")
def echo(echo: str) -> dict[str, str]:
    return {"echo": echo}
