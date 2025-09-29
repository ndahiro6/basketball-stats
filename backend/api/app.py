"""Module for FastAPI app."""

import logging
from contextlib import asynccontextmanager
from select import select

import uvicorn
from fastapi import FastAPI, Response

from .database import DB
from .routes import router

logger = logging.getLogger(__name__)

app = FastAPI()

app.include_router(router)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await DB.get()
    logger.info("Ready.")

    yield

    # Clean up and release the resources
    await DB.dispose()
    logger.info("Database connections closed")


@app.api_route("/health", methods=["HEAD", "GET", "OPTIONS"], include_in_schema=False)
async def check_health():
    logger.debug("Checking reader and writer")
    from database import Context

    ctx = Context()
    async with ctx("", "", "", "") as ctx:
        await ctx.reader.scalar(select(1))
        await ctx.writer.scalar(select(1))

    logger.debug("Healthcheck succeeded")
    return Response(status_code=200, content={"healthy": True})


@app.get("/")
async def read_root():
    """Return simple message."""
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
