"""Generic API response schemas."""

from pydantic import BaseModel
from typing import Optional, Any


class APIResponse(BaseModel):
    success: bool = True
    message: str = "Operation successful"
    data: Optional[Any] = None


class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    detail: Optional[str] = None


class VerificationResult(BaseModel):
    evidence_id: str
    is_valid: bool
    original_hash: str
    current_hash: str
    verified_at: str
    verified_by: str
    blockchain_tx_id: Optional[str] = None
    status: str  # "passed" or "failed"
