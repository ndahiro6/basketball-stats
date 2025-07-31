"""Module for FastAPI app."""

import uvicorn
from fastapi import FastAPI

from .routes import router

app = FastAPI()

app.include_router(router)


@app.get("/")
def read_root():
    """Return simple message."""
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
