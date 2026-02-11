from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from src.schemas.user import RegisterUserRequest, RegisterUserResponse, LoginUserRequest, LoginUserResponse
from src.database.database_config import DatabaseSession
from src.utils.security import hash_password, verify_password, create_access_token
from src.models.user import User
from sqlalchemy import select

# ====================================
# === other way to deal with login ===
# ====================================

# --- method 1 ---
# from fastapi.security import APIKeyHeader
# api_key_header = APIKeyHeader(name="Authorization")
# token: str = Depends(api_key_header)

# --- method 2 ---
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# security_scheme = HTTPBearer()
# token: Annotated[HTTPAuthorizationCredentials, Depends(security_scheme)]
# jwt_string = token.credentials

router = APIRouter(tags=["auth"])


@router.post("/register", response_model=RegisterUserResponse, status_code=status.HTTP_201_CREATED)
async def register_new_user(request: RegisterUserRequest, db: DatabaseSession):
    try:
        stmt = select(User).where(User.email == request.email)
        result = await db.execute(stmt)
        user = result.scalar_one_or_none()
        if user:
            raise HTTPException(
                status_code=400,
                detail={"message": "user already exist"}
            )

        hashed_password = hash_password(request.password)

        new_user = User(
            email=request.email,
            hashed_password=hashed_password
        )
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        return new_user
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.post("/token", response_model=LoginUserResponse)
async def login_new_user(db: DatabaseSession, request: OAuth2PasswordRequestForm = Depends(),):
    try:
        stmt = select(User).where(User.email == request.username)
        result = await db.execute(stmt)
        user = result.scalar_one_or_none()

        if not user or not verify_password(request.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        access_token = create_access_token(data={"sub": user.email})
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")
