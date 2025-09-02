"""
Endpoints para verificação de saúde da aplicação.
"""
from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.schemas.healthcheck import HealthCheckResponse
from app.services.healthcheck import HealthCheckService

router = APIRouter()


@router.get(
    "/healthcheck",
    response_model=HealthCheckResponse,
    status_code=status.HTTP_200_OK,
    summary="Verificação de Saúde",
    description="Endpoint para verificar se a aplicação e seus serviços estão funcionando corretamente",
    tags=["Health Check"]
)
async def healthcheck() -> HealthCheckResponse:
    """
    Verifica o status de saúde da aplicação e seus serviços.
    
    Returns:
        HealthCheckResponse: Status completo da aplicação
    """
    health_status = HealthCheckService.get_health_status()
    
    # Retorna status HTTP 503 se algum serviço crítico estiver indisponível
    if health_status.status == "unhealthy":
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content=health_status.model_dump()
        )
    
    return health_status


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    status_code=status.HTTP_200_OK,
    summary="Verificação de Saúde Simples",
    description="Alias para o endpoint de healthcheck",
    tags=["Health Check"]
)
async def health() -> HealthCheckResponse:
    """
    Alias para o endpoint de healthcheck.
    
    Returns:
        HealthCheckResponse: Status completo da aplicação
    """
    return await healthcheck()


@router.get(
    "/ping",
    status_code=status.HTTP_200_OK,
    summary="Ping Simples",
    description="Endpoint simples para verificar se a aplicação está respondendo",
    tags=["Health Check"]
)
async def ping() -> dict:
    """
    Endpoint simples para verificar se a aplicação está respondendo.
    
    Returns:
        dict: Resposta simples com "pong"
    """
    return {"message": "pong", "status": "ok"}
