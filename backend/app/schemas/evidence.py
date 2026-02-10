"""Pydantic schemas for evidence."""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class EvidenceType(str, Enum):
    PHYSICAL = "physical"
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    DOCUMENT = "document"


class EvidenceStatus(str, Enum):
    VERIFIED = "verified"
    PENDING = "pending"
    TAMPERED = "tampered"
    SEALED = "sealed"


class LocationData(BaseModel):
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    address: Optional[str] = None


class EvidenceCreate(BaseModel):
    case_id: str = Field(..., description="Associated case ID")
    evidence_type: EvidenceType = Field(..., description="Type of evidence")
    description: str = Field(..., min_length=10, description="Evidence description")
    location: Optional[LocationData] = None
    tags: Optional[List[str]] = Field(default=[], description="Evidence tags")


class EvidenceResponse(BaseModel):
    evidence_id: str
    case_id: str
    evidence_type: EvidenceType
    description: str
    status: EvidenceStatus = EvidenceStatus.VERIFIED
    ipfs_cid: Optional[str] = None
    file_hash: Optional[str] = None
    file_name: Optional[str] = None
    file_size: Optional[int] = None
    current_custodian: Optional[str] = None
    custodian_name: Optional[str] = None
    collected_by: Optional[str] = None
    collector_name: Optional[str] = None
    collected_at: Optional[str] = None
    location: Optional[LocationData] = None
    tags: List[str] = []
    blockchain_tx_id: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class EvidenceUpdate(BaseModel):
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    status: Optional[EvidenceStatus] = None


class EvidenceListResponse(BaseModel):
    items: List[EvidenceResponse]
    total: int
    page: int = 1
    page_size: int = 20
