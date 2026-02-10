"""Application configuration using Pydantic Settings."""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = "Crime Evidence Management API"
    APP_ENV: str = "development"
    DEBUG: bool = True

    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    # Supabase
    SUPABASE_URL: str = "https://your-project.supabase.co"
    SUPABASE_KEY: str = "your-anon-key"
    SUPABASE_SERVICE_KEY: str = "your-service-role-key"

    # JWT
    JWT_SECRET_KEY: str = "super-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Hyperledger Fabric
    FABRIC_PEER_ENDPOINT: str = "localhost:7051"
    FABRIC_ORDERER_ENDPOINT: str = "localhost:7050"
    FABRIC_CA_ENDPOINT: str = "localhost:7054"
    FABRIC_CHANNEL_NAME: str = "evidence-channel"
    FABRIC_CHAINCODE_NAME: str = "evidence-contract"
    FABRIC_MSP_ID: str = "Org1MSP"
    FABRIC_CERT_PATH: str = ""
    FABRIC_KEY_PATH: str = ""

    # IPFS
    IPFS_API_URL: str = "/ip4/127.0.0.1/tcp/5001"
    IPFS_GATEWAY_URL: str = "http://localhost:8080"

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    # Logging
    LOG_LEVEL: str = "INFO"

    # AI Services
    ENABLE_OCR: bool = False
    ENABLE_AI_ASSISTANT: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
