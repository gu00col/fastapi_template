"""
Schemas base para validação de dados com Pydantic.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Schema base com configurações comuns."""
    
    model_config = ConfigDict(
        from_attributes=True,
        validate_assignment=True,
        arbitrary_types_allowed=True
    )


class TimestampMixin(BaseSchema):
    """Mixin para campos de timestamp."""
    
    created_at: datetime
    updated_at: datetime


class BaseResponseSchema(BaseSchema):
    """Schema base para respostas da API."""
    
    id: int
    created_at: datetime
    updated_at: datetime
