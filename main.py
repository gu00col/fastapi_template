"""
Arquivo principal da aplicação FastAPI.
"""
import logging
import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.api import api_router
from app.core.config import settings
from app.db.database import create_tables

# Configuração de logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL.upper()),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Gerencia o ciclo de vida da aplicação.
    
    Args:
        app: Instância da aplicação FastAPI
    """
    # Startup
    logger.info("Iniciando aplicação FastAPI...")
    
    # Cria tabelas do banco de dados se habilitado
    if settings.USE_DATABASE:
        logger.info("Criando tabelas do banco de dados...")
        try:
            create_tables()
            logger.info("Tabelas criadas com sucesso!")
        except Exception as e:
            logger.error(f"Erro ao criar tabelas: {e}")
    
    # Verifica conexão com Redis se habilitado
    if settings.USE_REDIS:
        from app.db.redis_client import redis_service
        if redis_service.is_available():
            logger.info("Conexão com Redis estabelecida!")
        else:
            logger.warning("Falha na conexão com Redis!")
    
    logger.info(f"Aplicação {settings.APP_NAME} v{settings.APP_VERSION} iniciada!")
    logger.info(f"Ambiente: {settings.ENVIRONMENT}")
    logger.info(f"Debug: {settings.DEBUG}")
    
    yield
    
    # Shutdown
    logger.info("Encerrando aplicação...")


# Criação da instância FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Template FastAPI com PostgreSQL, Redis e melhores práticas",
    openapi_url=f"{settings.API_V1_STR}/openapi.json" if settings.DEBUG else None,
    docs_url=f"{settings.API_V1_STR}/docs" if settings.DEBUG else None,
    redoc_url=f"{settings.API_V1_STR}/redoc" if settings.DEBUG else None,
    lifespan=lifespan
)

# Configuração de CORS
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


# Middleware para logging de requisições
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """
    Middleware para logging de requisições HTTP.
    
    Args:
        request: Requisição HTTP
        call_next: Próximo middleware na cadeia
        
    Returns:
        Response: Resposta HTTP
    """
    start_time = time.time()
    
    # Log da requisição
    logger.info(f"Requisição: {request.method} {request.url}")
    
    # Processa a requisição
    response = await call_next(request)
    
    # Calcula tempo de processamento
    process_time = time.time() - start_time
    
    # Log da resposta
    logger.info(
        f"Resposta: {response.status_code} - "
        f"Tempo: {process_time:.4f}s - "
        f"{request.method} {request.url}"
    )
    
    # Adiciona header com tempo de processamento
    response.headers["X-Process-Time"] = str(process_time)
    
    return response


# Handler global para exceções
@app.exception_handler(500)
async def internal_server_error_handler(request: Request, exc: Exception):
    """
    Handler para erros internos do servidor.
    
    Args:
        request: Requisição HTTP
        exc: Exceção ocorrida
        
    Returns:
        JSONResponse: Resposta de erro formatada
    """
    logger.error(f"Erro interno: {exc}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Erro interno do servidor",
            "message": "Ocorreu um erro inesperado. Tente novamente mais tarde.",
            "type": "internal_server_error"
        }
    )


# Incluir routers da API
app.include_router(api_router, prefix=settings.API_V1_STR)


# Rota raiz
@app.get("/", include_in_schema=False)
async def root():
    """
    Rota raiz da aplicação.
    
    Returns:
        dict: Informações básicas da aplicação
    """
    return {
        "message": f"Bem-vindo ao {settings.APP_NAME}!",
        "version": settings.APP_VERSION,
        "docs": f"{settings.API_V1_STR}/docs" if settings.DEBUG else "Documentação disponível apenas em desenvolvimento",
        "healthcheck": f"{settings.API_V1_STR}/healthcheck"
    }


if __name__ == "__main__":
    print("⚠️  Para executar a aplicação, use:")
    print("   python run.py")
    print()
    print("📖 Ou instale uvicorn e execute:")
    print("   pip install uvicorn")
    print("   uvicorn main:app --reload --host 0.0.0.0 --port 8000")
