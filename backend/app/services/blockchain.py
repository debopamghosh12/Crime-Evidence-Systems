"""Mock Hyperledger Fabric blockchain service for development.

In production, this would connect to a real Fabric network via gRPC gateway.
For development, it simulates blockchain operations with in-memory storage.
"""

import hashlib
import json
import uuid
from datetime import datetime
from typing import Dict, List, Optional

from app.utils.logger import logger


class BlockchainService:
    """Mock blockchain service simulating Hyperledger Fabric."""

    def __init__(self):
        # In-memory ledger
        self._ledger: Dict[str, dict] = {}
        self._transactions: List[dict] = []
        self._connected = True
        logger.info("Blockchain Mock Service initialized (in-memory ledger)")

    @property
    def is_connected(self) -> bool:
        return self._connected

    def _generate_tx_id(self) -> str:
        """Generate a mock transaction ID."""
        return f"0x{uuid.uuid4().hex[:64]}"

    def _generate_signature(self, user_id: str) -> str:
        """Generate a mock digital signature."""
        sig_data = f"{user_id}:{datetime.utcnow().isoformat()}"
        return f"0x{hashlib.sha256(sig_data.encode()).hexdigest()[:40]}"

    async def register_evidence(self, evidence_data: dict) -> dict:
        """Register new evidence on the mock blockchain."""
        evidence_id = evidence_data.get("evidenceId", str(uuid.uuid4()))
        tx_id = self._generate_tx_id()
        timestamp = datetime.utcnow().isoformat()

        ledger_entry = {
            "evidenceId": evidence_id,
            "caseId": evidence_data.get("caseId"),
            "evidenceType": evidence_data.get("evidenceType"),
            "description": evidence_data.get("description"),
            "ipfsCID": evidence_data.get("ipfsCID"),
            "fileHash": evidence_data.get("fileHash"),
            "status": "verified",
            "custodian": evidence_data.get("officerId"),
            "collectedBy": evidence_data.get("officerId"),
            "collectedAt": timestamp,
            "location": evidence_data.get("location"),
            "chainOfCustody": [
                {
                    "action": "collected",
                    "user": evidence_data.get("officerId"),
                    "timestamp": timestamp,
                    "signature": self._generate_signature(evidence_data.get("officerId", "")),
                    "txId": tx_id,
                }
            ],
        }

        self._ledger[evidence_id] = ledger_entry
        self._transactions.append(
            {
                "txId": tx_id,
                "type": "registerEvidence",
                "evidenceId": evidence_id,
                "timestamp": timestamp,
                "data": ledger_entry,
            }
        )

        logger.info(f"Evidence registered on blockchain: {evidence_id} (tx: {tx_id})")
        return {"evidenceId": evidence_id, "txId": tx_id, "entry": ledger_entry}

    async def transfer_custody(
        self, evidence_id: str, from_user: str, to_user: str, reason: str
    ) -> dict:
        """Transfer evidence custody on the mock blockchain."""
        if evidence_id not in self._ledger:
            raise ValueError(f"Evidence {evidence_id} does not exist on blockchain")

        entry = self._ledger[evidence_id]
        tx_id = self._generate_tx_id()
        timestamp = datetime.utcnow().isoformat()

        # Update custodian
        entry["custodian"] = to_user
        entry["chainOfCustody"].append(
            {
                "action": "transferred",
                "from": from_user,
                "to": to_user,
                "reason": reason,
                "timestamp": timestamp,
                "signature": self._generate_signature(from_user),
                "txId": tx_id,
            }
        )

        self._transactions.append(
            {
                "txId": tx_id,
                "type": "transferCustody",
                "evidenceId": evidence_id,
                "timestamp": timestamp,
                "from": from_user,
                "to": to_user,
            }
        )

        logger.info(f"Custody transferred: {evidence_id} from {from_user} to {to_user} (tx: {tx_id})")
        return {"evidenceId": evidence_id, "txId": tx_id, "entry": entry}

    async def verify_integrity(self, evidence_id: str, current_hash: str) -> dict:
        """Verify evidence integrity by comparing hashes."""
        if evidence_id not in self._ledger:
            raise ValueError(f"Evidence {evidence_id} does not exist on blockchain")

        entry = self._ledger[evidence_id]
        original_hash = entry.get("fileHash", "")
        is_valid = original_hash == current_hash
        tx_id = self._generate_tx_id()
        timestamp = datetime.utcnow().isoformat()

        # Log verification event
        entry["chainOfCustody"].append(
            {
                "action": "verified",
                "timestamp": timestamp,
                "result": "passed" if is_valid else "failed",
                "txId": tx_id,
            }
        )

        if not is_valid:
            entry["status"] = "tampered"

        self._transactions.append(
            {
                "txId": tx_id,
                "type": "verifyIntegrity",
                "evidenceId": evidence_id,
                "timestamp": timestamp,
                "result": "passed" if is_valid else "failed",
            }
        )

        logger.info(f"Integrity verification: {evidence_id} → {'PASSED' if is_valid else 'FAILED'}")
        return {
            "evidenceId": evidence_id,
            "isValid": is_valid,
            "originalHash": original_hash,
            "currentHash": current_hash,
            "txId": tx_id,
        }

    async def get_evidence_history(self, evidence_id: str) -> list:
        """Get the chain of custody history for evidence."""
        if evidence_id not in self._ledger:
            raise ValueError(f"Evidence {evidence_id} does not exist on blockchain")

        entry = self._ledger[evidence_id]
        return entry.get("chainOfCustody", [])

    async def get_transaction(self, tx_id: str) -> Optional[dict]:
        """Get a specific transaction by ID."""
        for tx in self._transactions:
            if tx["txId"] == tx_id:
                return tx
        return None

    async def get_ledger_entry(self, evidence_id: str) -> Optional[dict]:
        """Get the current ledger entry for evidence."""
        return self._ledger.get(evidence_id)


# Singleton instance
blockchain_service = BlockchainService()
