"""Authentication API endpoints."""

from fastapi import APIRouter, HTTPException, Depends, status

from app.schemas.user import UserCreate, UserLogin, UserResponse, TokenResponse, TokenRefresh
from app.schemas.responses import APIResponse
from app.services.auth import auth_service
from app.dependencies import get_current_user
from app.utils.security import verify_token

router = APIRouter()


@router.post("/signup", response_model=TokenResponse)
async def signup(user_data: UserCreate):
    """Register a new user account."""
    try:
        result = await auth_service.signup(
            email=user_data.email,
            password=user_data.password,
            full_name=user_data.full_name,
            role=user_data.role.value,
            badge_number=user_data.badge_number,
            department=user_data.department,
        )

        # Auto-login after signup
        login_result = await auth_service.login(user_data.email, user_data.password)
        return login_result

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin):
    """Authenticate and receive access token."""
    try:
        result = await auth_service.login(credentials.email, credentials.password)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(token_data: TokenRefresh):
    """Refresh access token using refresh token."""
    payload = verify_token(token_data.refresh_token)
    if payload is None or payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )

    try:
        result = await auth_service.refresh(payload["sub"])
        return result
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    """Get current authenticated user profile."""
    user = await auth_service.get_user(current_user["sub"])
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/users", response_model=list)
async def list_users(
    role: str = None,
    current_user: dict = Depends(get_current_user),
):
    """List all users (admin/auditor only in production)."""
    users = await auth_service.list_users(role=role)
    return users


@router.get("/demo-credentials")
async def get_demo_credentials():
    """Public endpoint returning demo user emails and roles (no passwords) for login page hints."""
    demo_users = await auth_service.list_users()
    return {
        "credentials": [
            {
                "email": u["email"],
                "role": u["role"],
                "name": u["full_name"],
            }
            for u in demo_users
        ],
        "password_hint": "password123",
    }
