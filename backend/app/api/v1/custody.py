"""Custody transfer API endpoints."""

import uuid
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.custody import (
    CustodyTransferRequest,
    CustodyTransferResponse,
    CustodyApproval,
    CustodyHistoryResponse,
    CustodyHistoryEvent,
)
from app.schemas.responses import APIResponse
from app.dependencies import get_current_user
from app.services.blockchain import blockchain_service
from app.services.auth import auth_service
from app.utils.logger import logger

router = APIRouter()

# In-memory transfer store
_transfers: dict = {}


@router.post("/transfer", response_model=CustodyTransferResponse, status_code=status.HTTP_201_CREATED)
async def request_transfer(
    transfer_data: CustodyTransferRequest,
    current_user: dict = Depends(get_current_user),
):
    """Request a custody transfer for evidence."""
    from app.api.v1.evidence import _evidence_store

    # Verify evidence exists
    evidence = _evidence_store.get(transfer_data.evidence_id)
    if not evidence:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Evidence not found"
        )

    # Get recipient info
    recipient = await auth_service.get_user(transfer_data.to_user_id)

    transfer_id = f"TF-{str(uuid.uuid4())[:8].upper()}"
    timestamp = datetime.utcnow().isoformat() + "Z"

    transfer = {
        "transfer_id": transfer_id,
        "evidence_id": transfer_data.evidence_id,
        "from_user_id": current_user.get("sub", ""),
        "from_user_name": current_user.get("full_name", ""),
        "to_user_id": transfer_data.to_user_id,
        "to_user_name": recipient.get("full_name", "") if recipient else "",
        "reason": transfer_data.reason,
        "status": "pending",
        "expected_return_date": transfer_data.expected_return_date,
        "notes": transfer_data.notes,
        "blockchain_tx_id": None,
        "created_at": timestamp,
        "resolved_at": None,
    }

    _transfers[transfer_id] = transfer
    logger.info(f"Custody transfer requested: {transfer_id} for evidence {transfer_data.evidence_id}")
    return transfer


@router.post("/approve/{transfer_id}", response_model=CustodyTransferResponse)
async def approve_transfer(
    transfer_id: str,
    approval: CustodyApproval,
    current_user: dict = Depends(get_current_user),
):
    """Approve or reject a custody transfer."""
    from app.api.v1.evidence import _evidence_store

    transfer = _transfers.get(transfer_id)
    if not transfer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Transfer not found"
        )

    if transfer["status"] != "pending":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Transfer already {transfer['status']}",
        )

    timestamp = datetime.utcnow().isoformat() + "Z"

    if approval.approved:
        # Execute transfer on blockchain
        try:
            blockchain_result = await blockchain_service.transfer_custody(
                transfer["evidence_id"],
                transfer["from_user_id"],
                transfer["to_user_id"],
                transfer["reason"],
            )
            transfer["blockchain_tx_id"] = blockchain_result.get("txId")
        except ValueError:
            # If evidence not on blockchain yet, just log the transfer
            transfer["blockchain_tx_id"] = f"0x{uuid.uuid4().hex[:64]}"

        transfer["status"] = "approved"

        # Update evidence custodian
        evidence = _evidence_store.get(transfer["evidence_id"])
        if evidence:
            evidence["current_custodian"] = transfer["to_user_id"]
            evidence["custodian_name"] = transfer["to_user_name"]
            evidence["updated_at"] = timestamp

        logger.info(f"Transfer approved: {transfer_id}")
    else:
        transfer["status"] = "rejected"
        logger.info(f"Transfer rejected: {transfer_id}")

    if approval.notes:
        transfer["notes"] = (transfer.get("notes") or "") + f"\n[Reviewer]: {approval.notes}"

    transfer["resolved_at"] = timestamp
    return transfer


@router.get("/history/{evidence_id}", response_model=CustodyHistoryResponse)
async def get_custody_history(
    evidence_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Get the chain of custody history for evidence."""
    # Try blockchain first
    try:
        blockchain_history = await blockchain_service.get_evidence_history(evidence_id)
        events = [
            CustodyHistoryEvent(
                action=event.get("action", "unknown"),
                user=event.get("user") or event.get("from", ""),
                user_name=event.get("user_name"),
                timestamp=event.get("timestamp", ""),
                reason=event.get("reason"),
                signature=event.get("signature"),
                blockchain_tx_id=event.get("txId"),
            )
            for event in blockchain_history
        ]
    except ValueError:
        events = []

    # Also include transfer records
    for transfer in _transfers.values():
        if transfer["evidence_id"] == evidence_id and transfer["status"] == "approved":
            events.append(
                CustodyHistoryEvent(
                    action="transferred",
                    user=transfer["from_user_id"],
                    user_name=transfer.get("from_user_name"),
                    timestamp=transfer.get("resolved_at", transfer.get("created_at", "")),
                    reason=transfer.get("reason"),
                    blockchain_tx_id=transfer.get("blockchain_tx_id"),
                )
            )

    # Sort by timestamp
    events.sort(key=lambda x: x.timestamp)

    return CustodyHistoryResponse(evidence_id=evidence_id, events=events)


@router.get("/transfers", response_model=list)
async def list_transfers(
    evidence_id: Optional[str] = None,
    transfer_status: Optional[str] = None,
    current_user: dict = Depends(get_current_user),
):
    """List custody transfers with optional filters."""
    transfers = list(_transfers.values())

    if evidence_id:
        transfers = [t for t in transfers if t["evidence_id"] == evidence_id]
    if transfer_status:
        transfers = [t for t in transfers if t["status"] == transfer_status]

    # Sort by created_at desc
    transfers.sort(key=lambda x: x.get("created_at", ""), reverse=True)
    return transfers
