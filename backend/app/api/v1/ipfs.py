"""IPFS file operations API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from fastapi.responses import StreamingResponse
import io

from app.schemas.responses import APIResponse
from app.dependencies import get_current_user
from app.services.ipfs import ipfs_service
from app.services.hashing import hashing_service
from app.utils.logger import logger

router = APIRouter()


@router.post("/upload")
async def upload_to_ipfs(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user),
):
    """Upload a file to IPFS and return CID + hash."""
    file_data = await file.read()
    file_name = file.filename or "unnamed_file"

    # Compute hash
    file_hash = hashing_service.compute_sha256(file_data)

    # Upload to IPFS
    cid = ipfs_service.upload_file(file_data, file_name)

    logger.info(f"File uploaded to IPFS: {file_name} → {cid}")

    return {
        "success": True,
        "cid": cid,
        "file_name": file_name,
        "file_size": len(file_data),
        "file_hash": file_hash,
    }


@router.get("/download/{cid}")
async def download_from_ipfs(
    cid: str,
    current_user: dict = Depends(get_current_user),
):
    """Download a file from IPFS by CID."""
    file_data = ipfs_service.download_file(cid)

    if file_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"File not found in IPFS: {cid}",
        )

    return StreamingResponse(
        io.BytesIO(file_data),
        media_type="application/octet-stream",
        headers={"Content-Disposition": f"attachment; filename={cid}"},
    )


@router.get("/verify/{cid}")
async def verify_ipfs_file(
    cid: str,
    expected_hash: str,
    current_user: dict = Depends(get_current_user),
):
    """Verify a file from IPFS against an expected hash."""
    file_data = ipfs_service.download_file(cid)

    if file_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"File not found in IPFS: {cid}",
        )

    is_valid = hashing_service.verify_hash(file_data, expected_hash)
    current_hash = hashing_service.compute_sha256(file_data)

    return {
        "cid": cid,
        "is_valid": is_valid,
        "expected_hash": expected_hash,
        "current_hash": current_hash,
    }
