"""Pydantic schemas for custody transfers and audit logs."""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class TransferStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class CustodyTransferRequest(BaseModel):
    evidence_id: str = Field(..., description="Evidence ID to transfer")
    to_user_id: str = Field(..., description="Recipient user ID")
    reason: str = Field(..., min_length=5, description="Reason for transfer")
    expected_return_date: Optional[str] = None
    notes: Optional[str] = None


class CustodyTransferResponse(BaseModel):
    transfer_id: str
    evidence_id: str
    from_user_id: str
    from_user_name: Optional[str] = None
    to_user_id: str
    to_user_name: Optional[str] = None
    reason: str
    status: TransferStatus = TransferStatus.PENDING
    expected_return_date: Optional[str] = None
    notes: Optional[str] = None
    blockchain_tx_id: Optional[str] = None
    created_at: Optional[str] = None
    resolved_at: Optional[str] = None


class CustodyApproval(BaseModel):
    approved: bool = Field(..., description="Approve or reject the transfer")
    notes: Optional[str] = None


class CustodyHistoryEvent(BaseModel):
    action: str
    user: str
    user_name: Optional[str] = None
    timestamp: str
    reason: Optional[str] = None
    signature: Optional[str] = None
    blockchain_tx_id: Optional[str] = None


class CustodyHistoryResponse(BaseModel):
    evidence_id: str
    events: List[CustodyHistoryEvent]


class AuditLogEntry(BaseModel):
    id: Optional[int] = None
    evidence_id: Optional[str] = None
    action: str
    user_id: str
    user_name: Optional[str] = None
    timestamp: str
    details: Optional[dict] = None
    blockchain_tx_id: Optional[str] = None


class AuditLogResponse(BaseModel):
    items: List[AuditLogEntry]
    total: int
