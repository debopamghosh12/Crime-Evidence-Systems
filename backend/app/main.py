"""Crime Evidence Management System — FastAPI Application Entry Point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api.v1 import auth, evidence, custody, blockchain, ipfs
from app.utils.logger import logger

app = FastAPI(
    title="Crime Evidence Management System",
    description="Blockchain-based evidence management API with immutable chain of custody tracking",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(evidence.router, prefix="/api/v1/evidence", tags=["Evidence"])
app.include_router(custody.router, prefix="/api/v1/custody", tags=["Custody"])
app.include_router(blockchain.router, prefix="/api/v1/blockchain", tags=["Blockchain"])
app.include_router(ipfs.router, prefix="/api/v1/ipfs", tags=["IPFS"])


@app.get("/")
def root():
    return {
        "message": "Crime Evidence Management API",
        "version": "1.0.0",
        "docs": "/api/docs",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy", "environment": settings.APP_ENV}


@app.on_event("startup")
async def startup():
    logger.info(f"🚀 {settings.APP_NAME} starting in {settings.APP_ENV} mode")
    logger.info(f"📄 API docs: http://{settings.API_HOST}:{settings.API_PORT}/api/docs")


@app.on_event("shutdown")
async def shutdown():
    logger.info("Application shutting down")
