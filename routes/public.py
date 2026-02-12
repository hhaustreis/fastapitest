from fastapi import APIRouter

router = APIRouter()

@router.get("/hei")
async def hei():
    """Open endpoint - no authentication required"""
    return {"message": "Hei! Dette er en åpen endpoint."}

@router.get("/kult")
async def kult():
    """Open endpoint - no authentication required"""
    return {"message": "Kult! Dette er også en åpen endpoint."}
