from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


# User Signup Request
class UserCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=10)
    password: str = Field(..., min_length=6)


# User Response
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    created_at: datetime

    class Config:
        from_attributes = True


# User Login Request
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)


# Token Response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user_name: str


# Forgot Password Request
class ForgotPasswordRequest(BaseModel):
    email: EmailStr


# Reset Password Request
class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=6)