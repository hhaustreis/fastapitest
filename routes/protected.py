from fastapi import APIRouter, Depends
from auth import verify_jwt_token

router = APIRouter()

@router.get("/hemmelig")
async def hemmelig(current_user: dict = Depends(verify_jwt_token)):
    """Protected endpoint - requires valid JWT token"""
    return {
        "message": "Dette er hemmelig informasjon!",
        "user": current_user["sub"],
        "user_id": current_user["user_id"]
    }
