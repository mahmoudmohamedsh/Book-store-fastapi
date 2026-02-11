from pydantic import BaseModel, Field


class RegisterUserRequest(BaseModel):
    email: str = Field(..., min_length=1)
    password: str = Field(..., min_length=6)


class RegisterUserResponse(BaseModel):
    id: int
    email: str

    model_config = {
        "from_attributes": True
    }


class LoginUserRequest(BaseModel):
    email: str = Field(..., min_length=1)
    password: str = Field(..., min_length=6)


class LoginUserResponse(BaseModel):
    access_token: str
    token_type: str

    model_config = {
        "from_attributes": True
    }
