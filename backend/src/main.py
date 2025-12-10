from fastapi import FastAPI
from src.api import content_api, auth_api, profile_api, rag_api
from contextlib import asynccontextmanager
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting up AI/Robotics Book Backend")
    # Here we could initialize connections to Qdrant, Neon, etc.
    yield
    # Shutdown
    logger.info("Shutting down AI/Robotics Book Backend")

# Create FastAPI app
app = FastAPI(
    title="AI/Spec-Driven Robotics Book API",
    description="Backend API for the AI/Spec-Driven Robotics Book with RAG capabilities",
    version="1.0.0",
    lifespan=lifespan
)

# Include API routes
app.include_router(content_api.router, prefix="/api/content", tags=["content"])
app.include_router(auth_api.router, prefix="/api/auth", tags=["auth"])
app.include_router(profile_api.router, prefix="/api/profile", tags=["profile"])
app.include_router(rag_api.router, prefix="/api/rag", tags=["rag"])

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "AI/Robotics Book Backend"}

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the AI/Spec-Driven Robotics Book Backend"}