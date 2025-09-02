"""
Router principal da API v1.
"""
from fastapi import APIRouter

from app.api.v1 import healthcheck
from app.core.config import settings

api_router = APIRouter()

# Inclui as rotas de healthcheck
api_router.include_router(
    healthcheck.router,
    tags=["Health Check"]
)

# Aqui você pode incluir outros routers conforme necessário
# api_router.include_router(users.router, prefix="/users", tags=["Users"])
# api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
