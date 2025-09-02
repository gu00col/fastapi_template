"""
Schemas para healthcheck da aplicação.
"""
from typing import Dict, Optional
from pydantic import Field

from app.schemas.base import BaseSchema


class HealthCheckResponse(BaseSchema):
    """Schema para resposta do healthcheck."""
    
    status: str = Field(..., description="Status geral da aplicação")
    version: str = Field(..., description="Versão da aplicação")
    environment: str = Field(..., description="Ambiente de execução")
    timestamp: str = Field(..., description="Timestamp da verificação")
    services: Dict[str, bool] = Field(..., description="Status dos serviços externos")
    uptime: Optional[str] = Field(None, description="Tempo de atividade da aplicação")


class ServiceStatus(BaseSchema):
    """Schema para status de um serviço."""
    
    name: str = Field(..., description="Nome do serviço")
    status: bool = Field(..., description="Status do serviço (True=ativo, False=inativo)")
    message: Optional[str] = Field(None, description="Mensagem adicional sobre o status")
