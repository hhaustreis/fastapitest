from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from auth import verify_base64_token, create_jwt_token

router = APIRouter()

class AuthRequest(BaseModel):
    token: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

@router.post("/authenticate", response_model=TokenResponse)
async def authenticate(auth_request: AuthRequest):
    """
    Authenticate with a base64 encoded token and receive a JWT token.
    Send your token as: {"token": "your_base64_token_here"}
    Example: {"token": "dXNlcjE6cGFzc3dvcmQxMjM="}
    """
    user_data = verify_base64_token(auth_request.token)
    
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )
    
    # Create JWT token with user data
    jwt_token = create_jwt_token({
        "sub": user_data["username"],
        "user_id": user_data["user_id"]
    })
    
    return TokenResponse(access_token=jwt_token, token_type="bearer")
