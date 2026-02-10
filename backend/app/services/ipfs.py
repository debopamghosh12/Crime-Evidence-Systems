"""Mock IPFS service for development.

In production, this would connect to a real IPFS node via ipfshttpclient.
For development, it simulates IPFS by storing files locally and generating mock CIDs.
"""

import hashlib
import os
import uuid
from pathlib import Path
from typing import Optional

from app.utils.logger import logger


# Local storage directory for mock IPFS
MOCK_IPFS_DIR = Path("./mock_ipfs_storage")
MOCK_IPFS_DIR.mkdir(parents=True, exist_ok=True)


class IPFSService:
    """Mock IPFS service that stores files locally."""

    def __init__(self):
        self.storage_dir = MOCK_IPFS_DIR
        logger.info(f"IPFS Mock Service initialized. Storage: {self.storage_dir.absolute()}")

    def upload_file(self, file_data: bytes, file_name: str = "") -> str:
        """Upload file to mock IPFS and return a CID-like hash."""
        # Generate a content-based hash (similar to real IPFS CID)
        content_hash = hashlib.sha256(file_data).hexdigest()
        cid = f"Qm{content_hash[:44]}"  # Mock CID format

        # Store the file locally
        file_path = self.storage_dir / cid
        with open(file_path, "wb") as f:
            f.write(file_data)

        # Store metadata
        meta_path = self.storage_dir / f"{cid}.meta"
        with open(meta_path, "w") as f:
            f.write(f"{file_name}\n{len(file_data)}")

        logger.info(f"File uploaded to mock IPFS: {cid} ({file_name}, {len(file_data)} bytes)")
        return cid

    def download_file(self, cid: str) -> Optional[bytes]:
        """Download file from mock IPFS using CID."""
        file_path = self.storage_dir / cid
        if not file_path.exists():
            logger.warning(f"File not found in mock IPFS: {cid}")
            return None

        with open(file_path, "rb") as f:
            data = f.read()

        logger.info(f"File downloaded from mock IPFS: {cid} ({len(data)} bytes)")
        return data

    def pin_file(self, cid: str) -> bool:
        """Pin file (no-op in mock, files are always persisted)."""
        file_path = self.storage_dir / cid
        exists = file_path.exists()
        if exists:
            logger.info(f"File pinned in mock IPFS: {cid}")
        else:
            logger.warning(f"Cannot pin - file not found: {cid}")
        return exists

    def file_exists(self, cid: str) -> bool:
        """Check if a file exists in mock IPFS."""
        return (self.storage_dir / cid).exists()


ipfs_service = IPFSService()
