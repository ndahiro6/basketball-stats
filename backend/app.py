from fastapi import FastAPI  # noqa: D100

app = FastAPI()

@app.get("/")
def read_root():
    """Return simple message."""
    return {"message": "Hello, World!"}
