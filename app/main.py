from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up...")
    yield
    print("Shutting down...")

app = FastAPI(
    title = "URL Shortener",
    description = "Shorten your URLs and track analytics",
    version = "0.1.0",
    lifespan = lifespan,
    docs_url = "/docs" if settings.app_env == "development" else None,
    redoc_url = "/redoc" if settings.app_env == "development" else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

@app.get("/health", tags = ["Health"])
async def health_check() -> dic:
    return {
        "status":"healthy",
        "environment":settings.app_env,
        "version":"0.1.0",
    }