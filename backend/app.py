from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    """Return simple message."""
    return {"message": "Hello, World!"}
