import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.core.config import settings
from app.core.logging import setup_logging
from app.db.session import engine
from app.api.cars import router as cars_router
from app.api.recommend import router as recommend_router

# Setup structured logging prior to startup
setup_logging()
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI lifespan manager handling startup and shutdown events.
    Verifies database connection on startup.
    """
    logger.info("Initializing application resources...")
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
            logger.info("Database connectivity verified on startup.")
    except Exception as e:
        logger.critical(f"Failed to establish database connection during startup: {e}")
    
    yield
    
    logger.info("Shutting down application resources...")
    await engine.dispose()
    logger.info("Database engine resources cleaned up.")

app = FastAPI(
    title="AI-Powered Car Decision Assistant",
    version="1.0.0",
    description="Deterministic recommendation engine with AI-generated narratives.",
    lifespan=lifespan
)

# Register endpoints routers
app.include_router(cars_router)
app.include_router(recommend_router)

# CORS configuration allowing local dev React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    """
    System health check endpoint.
    """
    return {"status": "healthy"}
