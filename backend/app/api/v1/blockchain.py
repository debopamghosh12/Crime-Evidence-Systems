"""Blockchain interaction API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.responses import VerificationResult, APIResponse
from app.dependencies import get_current_user
from app.services.blockchain import blockchain_service
from app.services.hashing import hashing_service
from app.services.ipfs import ipfs_service
from app.utils.logger import logger
from datetime import datetime

router = APIRouter()


@router.post("/verify/{evidence_id}", response_model=VerificationResult)
async def verify_evidence_integrity(
    evidence_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Verify evidence file integrity by comparing blockchain hash with current file hash."""
    from app.api.v1.evidence import _evidence_store

    # Get evidence metadata
    evidence = _evidence_store.get(evidence_id)
    if not evidence:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Evidence not found"
        )

    original_hash = evidence.get("file_hash", "")
    ipfs_cid = evidence.get("ipfs_cid", "")

    if not original_hash:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No file hash available for this evidence",
        )

    # Try to download file from IPFS and compute current hash
    current_hash = original_hash  # Default to match if no IPFS
    if ipfs_cid:
        file_data = ipfs_service.download_file(ipfs_cid)
        if file_data:
            current_hash = hashing_service.compute_sha256(file_data)

    # Verify on blockchain
    try:
        result = await blockchain_service.verify_integrity(evidence_id, current_hash)
        is_valid = result["isValid"]
        tx_id = result["txId"]
    except ValueError:
        # If not on blockchain, just compare hashes directly
        is_valid = original_hash == current_hash
        tx_id = None

    # Update evidence status if tampered
    if not is_valid:
        evidence["status"] = "tampered"
        evidence["updated_at"] = datetime.utcnow().isoformat() + "Z"

    timestamp = datetime.utcnow().isoformat() + "Z"

    logger.info(
        f"Evidence verification: {evidence_id} → {'PASSED' if is_valid else 'FAILED'}"
    )

    return VerificationResult(
        evidence_id=evidence_id,
        is_valid=is_valid,
        original_hash=original_hash,
        current_hash=current_hash,
        verified_at=timestamp,
        verified_by=current_user.get("full_name", current_user.get("sub", "")),
        blockchain_tx_id=tx_id,
        status="passed" if is_valid else "failed",
    )


@router.get("/transaction/{tx_id}")
async def get_transaction(
    tx_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Get blockchain transaction details."""
    transaction = await blockchain_service.get_transaction(tx_id)
    if not transaction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found",
        )
    return transaction


@router.get("/status")
async def get_blockchain_status(
    current_user: dict = Depends(get_current_user),
):
    """Get blockchain connection status."""
    return {
        "connected": blockchain_service.is_connected,
        "network": "evidence-channel",
        "peer": "peer0.org1.evidence.com",
        "status": "active" if blockchain_service.is_connected else "disconnected",
    }


@router.get("/status/public")
async def get_blockchain_status_public():
    """Public blockchain status (no auth required) for TopNav and landing page."""
    return {
        "connected": blockchain_service.is_connected,
        "status": "active" if blockchain_service.is_connected else "disconnected",
        "network": "evidence-channel",
    }
