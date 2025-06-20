import uvicorn  # noqa: D100
from fastapi import FastAPI  # noqa: D100

app = FastAPI()


@app.get("/")
def read_root():
    """Return simple message."""
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
