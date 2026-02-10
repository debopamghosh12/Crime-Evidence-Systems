"""Authentication service using in-memory user store for development.

In production, this would integrate with Supabase Auth.
"""

import uuid
from datetime import datetime
from typing import Optional, Dict

from app.utils.security import hash_password, verify_password, create_access_token, create_refresh_token
from app.utils.logger import logger


class AuthService:
    """Authentication service with in-memory user management."""

    def __init__(self):
        # In-memory user store for development
        self._users: Dict[str, dict] = {}
        self._seed_demo_users()

    def _seed_demo_users(self):
        """Create demo users for development."""
        demo_users = [
            {
                "email": "officer@evidence.gov",
                "password": "password123",
                "full_name": "Officer J. Smith",
                "role": "officer",
                "badge_number": "5423",
                "department": "Metro Police Department",
            },
            {
                "email": "custodian@evidence.gov",
                "password": "password123",
                "full_name": "Custodian K. Lee",
                "role": "custodian",
                "badge_number": "3891",
                "department": "Evidence Management Unit",
            },
            {
                "email": "analyst@evidence.gov",
                "password": "password123",
                "full_name": "Analyst M. Johnson",
                "role": "analyst",
                "badge_number": "7214",
                "department": "Forensics Lab",
            },
            {
                "email": "prosecutor@evidence.gov",
                "password": "password123",
                "full_name": "Prosecutor R. Davis",
                "role": "prosecutor",
                "badge_number": None,
                "department": "District Attorney's Office",
            },
            {
                "email": "auditor@evidence.gov",
                "password": "password123",
                "full_name": "Auditor S. Wilson",
                "role": "auditor",
                "badge_number": "9012",
                "department": "Internal Affairs",
            },
        ]

        for user_data in demo_users:
            user_id = str(uuid.uuid4())
            self._users[user_id] = {
                "id": user_id,
                "email": user_data["email"],
                "password_hash": hash_password(user_data["password"]),
                "full_name": user_data["full_name"],
                "role": user_data["role"],
                "badge_number": user_data.get("badge_number"),
                "department": user_data.get("department"),
                "created_at": datetime.utcnow().isoformat(),
            }

        logger.info(f"Seeded {len(demo_users)} demo users")

    async def signup(
        self,
        email: str,
        password: str,
        full_name: str,
        role: str,
        badge_number: Optional[str] = None,
        department: Optional[str] = None,
    ) -> dict:
        """Register a new user."""
        # Check if email already exists
        for user in self._users.values():
            if user["email"] == email:
                raise ValueError("Email already registered")

        user_id = str(uuid.uuid4())
        user = {
            "id": user_id,
            "email": email,
            "password_hash": hash_password(password),
            "full_name": full_name,
            "role": role,
            "badge_number": badge_number,
            "department": department,
            "created_at": datetime.utcnow().isoformat(),
        }
        self._users[user_id] = user

        logger.info(f"User registered: {email} ({role})")
        return self._user_response(user)

    async def login(self, email: str, password: str) -> dict:
        """Authenticate a user and return tokens."""
        user = self._find_by_email(email)
        if not user:
            raise ValueError("Invalid credentials")

        if not verify_password(password, user["password_hash"]):
            raise ValueError("Invalid credentials")

        # Generate tokens
        token_data = {
            "sub": user["id"],
            "email": user["email"],
            "role": user["role"],
            "full_name": user["full_name"],
        }
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)

        logger.info(f"User logged in: {email}")
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "user": self._user_response(user),
        }

    async def refresh(self, user_id: str) -> dict:
        """Refresh access token."""
        user = self._users.get(user_id)
        if not user:
            raise ValueError("User not found")

        token_data = {
            "sub": user["id"],
            "email": user["email"],
            "role": user["role"],
            "full_name": user["full_name"],
        }
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "user": self._user_response(user),
        }

    async def get_user(self, user_id: str) -> Optional[dict]:
        """Get user by ID."""
        user = self._users.get(user_id)
        if user:
            return self._user_response(user)
        return None

    async def get_user_by_email(self, email: str) -> Optional[dict]:
        """Get user by email."""
        user = self._find_by_email(email)
        if user:
            return self._user_response(user)
        return None

    async def list_users(self, role: Optional[str] = None) -> list:
        """List all users, optionally filtered by role."""
        users = list(self._users.values())
        if role:
            users = [u for u in users if u["role"] == role]
        return [self._user_response(u) for u in users]

    def _find_by_email(self, email: str) -> Optional[dict]:
        for user in self._users.values():
            if user["email"] == email:
                return user
        return None

    def _user_response(self, user: dict) -> dict:
        return {
            "id": user["id"],
            "email": user["email"],
            "full_name": user["full_name"],
            "role": user["role"],
            "badge_number": user.get("badge_number"),
            "department": user.get("department"),
            "created_at": user.get("created_at"),
        }


# Singleton
auth_service = AuthService()
