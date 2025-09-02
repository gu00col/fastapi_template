"""
Schemas para validação de dados de usuário.
"""
from typing import Optional
from pydantic import EmailStr, Field

from app.schemas.base import BaseResponseSchema, BaseSchema


class UserBase(BaseSchema):
    """Schema base para usuário."""
    
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: Optional[str] = Field(None, max_length=255)
    bio: Optional[str] = None
    is_active: bool = True


class UserCreate(UserBase):
    """Schema para criação de usuário."""
    
    password: str = Field(..., min_length=8, max_length=100)


class UserUpdate(BaseSchema):
    """Schema para atualização de usuário."""
    
    email: Optional[EmailStr] = None
    username: Optional[str] = Field(None, min_length=3, max_length=100)
    full_name: Optional[str] = Field(None, max_length=255)
    bio: Optional[str] = None
    is_active: Optional[bool] = None
    password: Optional[str] = Field(None, min_length=8, max_length=100)


class UserResponse(UserBase, BaseResponseSchema):
    """Schema para resposta de usuário."""
    
    is_superuser: bool


class UserInDB(UserResponse):
    """Schema para usuário no banco de dados."""
    
    hashed_password: str
