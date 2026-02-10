"""SHA-256 hashing service for evidence files."""

import hashlib
from typing import BinaryIO


class HashingService:
    """Service for computing cryptographic hashes of evidence files."""

    @staticmethod
    def compute_sha256(file_data: bytes) -> str:
        """Compute SHA-256 hash of file data."""
        sha256_hash = hashlib.sha256(file_data).hexdigest()
        return sha256_hash

    @staticmethod
    def compute_sha256_stream(file: BinaryIO, chunk_size: int = 8192) -> str:
        """Compute SHA-256 hash of a file stream (for large files)."""
        sha256_hash = hashlib.sha256()
        while True:
            chunk = file.read(chunk_size)
            if not chunk:
                break
            sha256_hash.update(chunk)
        return sha256_hash.hexdigest()

    @staticmethod
    def verify_hash(file_data: bytes, expected_hash: str) -> bool:
        """Verify file data against an expected SHA-256 hash."""
        computed_hash = hashlib.sha256(file_data).hexdigest()
        return computed_hash == expected_hash


hashing_service = HashingService()
