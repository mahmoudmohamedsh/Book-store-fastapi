from fastapi import APIRouter , Depends , HTTPException
from typing import Annotated
from sqlalchemy import select
from src.utils.security import ActiveUser
from src.models.user import User



router = APIRouter(tags=["books"])

@router.get("/")
async def test(user:ActiveUser):
    try:
        stmt= select(User)
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")
