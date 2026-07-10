from pydantic import BaseModel, Field, EmailStr
from app.models.user import UserRole

class UserSignup(BaseModel):
    name: str = Field(..., min_length=3)
    email: EmailStr
    password: str = Field(..., min_length=6)
    role: UserRole = UserRole.BUYER

class UserSignin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=6)

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: dict

class TokenRefreshRequest(BaseModel):
    refresh_token: str
