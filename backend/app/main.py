from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os

from app.core.config import get_settings
from app.core.database import init_db
from app.api.routes import analysis, farmer, voice

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):

    init_db()
    os.makedirs(settings.upload_dir, exist_ok=True)
    print("[OK] KisanMind backend started")
    print("[DB] Database initialized")
    yield

    print("[STOP] KisanMind backend stopped")


app = FastAPI(
    title="KisanMind API",
    description="AI Agronomist for Rajasthan Farmers",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.mount("/uploads", StaticFiles(directory=settings.upload_dir), name="uploads")


app.include_router(analysis.router, prefix="/api")
app.include_router(farmer.router, prefix="/api")
app.include_router(voice.router, prefix="/api")


@app.get("/")
async def root():
    return {
        "message": "🌾 KisanMind API is running",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
