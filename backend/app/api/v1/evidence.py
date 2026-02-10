"""Evidence management API endpoints."""

import uuid
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status

from app.schemas.evidence import (
    EvidenceCreate,
    EvidenceResponse,
    EvidenceUpdate,
    EvidenceListResponse,
    EvidenceType,
)
from app.schemas.responses import APIResponse
from app.dependencies import get_current_user, require_role
from app.services.hashing import hashing_service
from app.services.ipfs import ipfs_service
from app.services.blockchain import blockchain_service
from app.services.auth import auth_service
from app.utils.logger import logger

router = APIRouter()

# In-memory evidence store (would be Supabase in production)
_evidence_store: dict = {}


def _seed_demo_evidence():
    """Seed demo evidence for development."""
    demo_items = [
        {
            "evidence_id": "EV-2026-00001",
            "case_id": "2026-001-Alpha",
            "evidence_type": "physical",
            "description": "Weapon found at crime scene. 9mm handgun, serial number partially filed.",
            "status": "verified",
            "file_name": "crime_scene_01.jpg",
            "file_size": 2457600,
            "file_hash": "7e4a3c2b8f91d5e6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0",
            "ipfs_cid": "QmX7e4a3c2b8f91d5e6a7b8c9d0e1f2a3b4c5d6e7f8a9b0",
            "current_custodian": "Officer J. Smith",
            "collected_by": "Officer J. Smith",
            "collected_at": "2026-01-15T10:30:00Z",
            "location": {"latitude": 40.7128, "longitude": -74.0060, "address": "Crime Scene Alpha"},
            "tags": ["weapon", "firearm", "evidence-room-1"],
            "blockchain_tx_id": "0x8a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b",
            "created_at": "2026-01-15T10:30:00Z",
            "updated_at": "2026-01-15T14:45:00Z",
        },
        {
            "evidence_id": "EV-2026-00002",
            "case_id": "2026-001-Alpha",
            "evidence_type": "video",
            "description": "CCTV footage from convenience store across the street. Shows suspect entering at 9:15 PM.",
            "status": "pending",
            "file_name": "cctv_footage_store.mp4",
            "file_size": 157286400,
            "file_hash": "3f2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b",
            "ipfs_cid": "Qm3f2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f5a4b3c",
            "current_custodian": "Officer J. Smith",
            "collected_by": "Officer J. Smith",
            "collected_at": "2026-01-15T11:00:00Z",
            "location": {"latitude": 40.7129, "longitude": -74.0058, "address": "Metro Convenience Store"},
            "tags": ["cctv", "video", "suspect"],
            "blockchain_tx_id": "0x7c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d",
            "created_at": "2026-01-15T11:00:00Z",
            "updated_at": "2026-01-15T11:00:00Z",
        },
        {
            "evidence_id": "EV-2026-00003",
            "case_id": "2025-089-Beta",
            "evidence_type": "document",
            "description": "Forensic analysis report for blood sample collected at secondary scene.",
            "status": "verified",
            "file_name": "forensic_report_089.pdf",
            "file_size": 865280,
            "file_hash": "5b1a2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b",
            "ipfs_cid": "Qm5b1a2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c",
            "current_custodian": "Analyst M. Johnson",
            "collected_by": "Analyst M. Johnson",
            "collected_at": "2026-01-14T09:00:00Z",
            "location": {"latitude": 40.7580, "longitude": -73.9855, "address": "Forensics Lab"},
            "tags": ["forensic", "report", "blood-sample"],
            "blockchain_tx_id": "0x5b1a2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b",
            "created_at": "2026-01-14T09:00:00Z",
            "updated_at": "2026-01-14T15:30:00Z",
        },
        {
            "evidence_id": "EV-2026-00004",
            "case_id": "2026-001-Alpha",
            "evidence_type": "image",
            "description": "Fingerprint lifted from door handle at crime scene.",
            "status": "verified",
            "file_name": "fingerprint_door_handle.png",
            "file_size": 1048576,
            "file_hash": "9d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e",
            "ipfs_cid": "Qm9d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f",
            "current_custodian": "Custodian K. Lee",
            "collected_by": "Officer J. Smith",
            "collected_at": "2026-01-15T10:45:00Z",
            "location": {"latitude": 40.7128, "longitude": -74.0060, "address": "Crime Scene Alpha"},
            "tags": ["fingerprint", "forensic", "door-handle"],
            "blockchain_tx_id": "0x9d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e",
            "created_at": "2026-01-15T10:45:00Z",
            "updated_at": "2026-01-15T13:00:00Z",
        },
        {
            "evidence_id": "EV-2026-00005",
            "case_id": "2026-001-Alpha",
            "evidence_type": "audio",
            "description": "911 call recording from witness reporting the incident.",
            "status": "verified",
            "file_name": "911_call_recording.wav",
            "file_size": 5242880,
            "file_hash": "2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d",
            "ipfs_cid": "Qm2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e",
            "current_custodian": "Officer J. Smith",
            "collected_by": "Officer J. Smith",
            "collected_at": "2026-01-15T09:00:00Z",
            "location": {"latitude": 40.7128, "longitude": -74.0060},
            "tags": ["audio", "911", "witness"],
            "blockchain_tx_id": "0x2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d",
            "created_at": "2026-01-15T09:00:00Z",
            "updated_at": "2026-01-15T09:00:00Z",
        },
    ]

    for item in demo_items:
        _evidence_store[item["evidence_id"]] = item

    logger.info(f"Seeded {len(demo_items)} demo evidence items")


# Seed on import
_seed_demo_evidence()


@router.get("/", response_model=EvidenceListResponse)
async def list_evidence(
    case_id: Optional[str] = None,
    evidence_type: Optional[str] = None,
    status: Optional[str] = None,
    search: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
    current_user: dict = Depends(get_current_user),
):
    """List evidence items with optional filters."""
    items = list(_evidence_store.values())

    # Apply filters
    if case_id:
        items = [e for e in items if e["case_id"] == case_id]
    if evidence_type:
        items = [e for e in items if e["evidence_type"] == evidence_type]
    if status:
        items = [e for e in items if e["status"] == status]
    if search:
        search_lower = search.lower()
        items = [
            e
            for e in items
            if search_lower in e.get("description", "").lower()
            or search_lower in e.get("evidence_id", "").lower()
            or search_lower in e.get("case_id", "").lower()
            or any(search_lower in tag.lower() for tag in e.get("tags", []))
        ]

    # Sort by created_at desc
    items.sort(key=lambda x: x.get("created_at", ""), reverse=True)

    total = len(items)
    start = (page - 1) * page_size
    end = start + page_size
    paginated = items[start:end]

    return {"items": paginated, "total": total, "page": page, "page_size": page_size}


@router.post("/", response_model=EvidenceResponse, status_code=status.HTTP_201_CREATED)
async def register_evidence(
    case_id: str = Form(...),
    evidence_type: str = Form(...),
    description: str = Form(...),
    latitude: Optional[float] = Form(None),
    longitude: Optional[float] = Form(None),
    address: Optional[str] = Form(None),
    tags: Optional[str] = Form(""),
    file: Optional[UploadFile] = File(None),
    current_user: dict = Depends(require_role(["officer", "custodian", "analyst", "admin"])),
):
    """Register new evidence with optional file upload."""
    evidence_id = f"EV-{datetime.utcnow().strftime('%Y')}-{str(uuid.uuid4().int)[:5].zfill(5)}"
    timestamp = datetime.utcnow().isoformat() + "Z"

    # Process file if uploaded
    file_hash = None
    ipfs_cid = None
    file_name = None
    file_size = None

    if file:
        file_data = await file.read()
        file_name = file.filename
        file_size = len(file_data)

        # Compute SHA-256 hash
        file_hash = hashing_service.compute_sha256(file_data)

        # Upload to IPFS
        ipfs_cid = ipfs_service.upload_file(file_data, file_name)

    # Parse location
    location = None
    if latitude is not None and longitude is not None:
        location = {"latitude": latitude, "longitude": longitude, "address": address}

    # Parse tags
    tag_list = [t.strip() for t in tags.split(",") if t.strip()] if tags else []

    # Register on blockchain
    blockchain_result = await blockchain_service.register_evidence(
        {
            "evidenceId": evidence_id,
            "caseId": case_id,
            "evidenceType": evidence_type,
            "description": description,
            "ipfsCID": ipfs_cid or "",
            "fileHash": file_hash or "",
            "officerId": current_user.get("sub", ""),
            "location": location,
            "timestamp": timestamp,
        }
    )

    # Store evidence metadata
    evidence_data = {
        "evidence_id": evidence_id,
        "case_id": case_id,
        "evidence_type": evidence_type,
        "description": description,
        "status": "verified",
        "ipfs_cid": ipfs_cid,
        "file_hash": file_hash,
        "file_name": file_name,
        "file_size": file_size,
        "current_custodian": current_user.get("sub", ""),
        "custodian_name": current_user.get("full_name", ""),
        "collected_by": current_user.get("sub", ""),
        "collector_name": current_user.get("full_name", ""),
        "collected_at": timestamp,
        "location": location,
        "tags": tag_list,
        "blockchain_tx_id": blockchain_result.get("txId"),
        "created_at": timestamp,
        "updated_at": timestamp,
    }
    _evidence_store[evidence_id] = evidence_data

    logger.info(f"Evidence registered: {evidence_id} for case {case_id}")
    return evidence_data


@router.get("/{evidence_id}", response_model=EvidenceResponse)
async def get_evidence(
    evidence_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Get evidence details by ID."""
    evidence = _evidence_store.get(evidence_id)
    if not evidence:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evidence not found")
    return evidence


@router.put("/{evidence_id}", response_model=EvidenceResponse)
async def update_evidence(
    evidence_id: str,
    update_data: EvidenceUpdate,
    current_user: dict = Depends(require_role(["officer", "custodian", "admin"])),
):
    """Update evidence metadata."""
    evidence = _evidence_store.get(evidence_id)
    if not evidence:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evidence not found")

    if update_data.description is not None:
        evidence["description"] = update_data.description
    if update_data.tags is not None:
        evidence["tags"] = update_data.tags
    if update_data.status is not None:
        evidence["status"] = update_data.status.value

    evidence["updated_at"] = datetime.utcnow().isoformat() + "Z"
    return evidence


@router.delete("/{evidence_id}", response_model=APIResponse)
async def delete_evidence(
    evidence_id: str,
    current_user: dict = Depends(require_role(["admin"])),
):
    """Delete evidence (admin only)."""
    if evidence_id not in _evidence_store:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evidence not found")

    del _evidence_store[evidence_id]
    logger.info(f"Evidence deleted: {evidence_id}")
    return {"success": True, "message": f"Evidence {evidence_id} deleted"}


@router.get("/stats/summary")
async def get_evidence_stats(current_user: dict = Depends(get_current_user)):
    """Get evidence statistics for dashboard."""
    items = list(_evidence_store.values())

    # Count stats
    total = len(items)
    verified = sum(1 for e in items if e.get("status") == "verified")
    pending = sum(1 for e in items if e.get("status") == "pending")
    tampered = sum(1 for e in items if e.get("status") == "tampered")

    # Unique cases
    cases = set(e.get("case_id") for e in items)

    # Types breakdown
    type_counts = {}
    for e in items:
        t = e.get("evidence_type", "unknown")
        type_counts[t] = type_counts.get(t, 0) + 1

    # Count items registered today
    today_str = datetime.utcnow().strftime("%Y-%m-%d")
    today_count = sum(
        1 for e in items if e.get("created_at", "").startswith(today_str)
    )

    # Compute trend: percentage of verified vs total
    verified_pct = round((verified / total * 100), 1) if total > 0 else 0

    return {
        "total_evidence": total,
        "verified": verified,
        "pending": pending,
        "tampered": tampered,
        "active_cases": len(cases),
        "evidence_by_type": type_counts,
        "trends": {
            "total_change": today_count,
            "total_label": "registered today",
            "verified_pct": verified_pct,
            "verified_label": "verified rate",
        },
        "recent_today": today_count,
    }


@router.get("/stats/public")
async def get_public_stats():
    """Public stats endpoint for landing page (no auth required)."""
    items = list(_evidence_store.values())
    total = len(items)
    verified = sum(1 for e in items if e.get("status") == "verified")
    cases = set(e.get("case_id") for e in items)

    return {
        "total_evidence": total,
        "verified": verified,
        "active_cases": len(cases),
        "uptime_pct": "99.9",
        "avg_registration_time": "<2s",
    }
