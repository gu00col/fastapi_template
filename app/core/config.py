"""
Configurações centralizadas da aplicação FastAPI.
"""
import os
from typing import List, Optional, Union
from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação."""
    
    # Configurações da Aplicação
    APP_NAME: str = "FastAPI Template"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "production"
    SECRET_KEY: str
    API_V1_STR: str = "/api/v1"
    
    # Configurações do Servidor
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 4
    
    # Configurações do Banco de Dados
    USE_DATABASE: bool = True
    DATABASE_URL: Optional[str] = None
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "user"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "fastapi_db"
    
    # Configurações do Redis
    USE_REDIS: bool = True
    REDIS_URL: Optional[str] = None
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: str = ""
    
    # Configurações de Logging
    LOG_LEVEL: str = "INFO"
    
    # Configurações de CORS
    BACKEND_CORS_ORIGINS: List[str] = []
    
    # Configurações de JWT
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Configurações de Rate Limiting
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 60
    
    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[str]:
        """Valida e monta as origens CORS."""
        if isinstance(v, str):
            if not v.startswith("["):
                # Split por vírgula se for string simples
                origins = [i.strip() for i in v.split(",")]
            else:
                # Tenta fazer parse de string JSON-like
                import ast
                try:
                    origins = ast.literal_eval(v)
                except (ValueError, SyntaxError):
                    origins = [v]
        elif isinstance(v, list):
            origins = v
        else:
            origins = [str(v)]
        
        # Converte para lista de strings, permitindo "*" para CORS
        result = []
        for origin in origins:
            origin_str = str(origin).strip()
            # Permite "*" como wildcard para CORS
            if origin_str == "*":
                result.append(origin_str)
            else:
                result.append(origin_str)
        
        return result
    
    def model_post_init(self, __context) -> None:
        """
        Pós-processamento após inicialização do modelo.
        Monta URLs de conexão se não fornecidas.
        """
        # Monta DATABASE_URL se não fornecida
        if not self.DATABASE_URL or self.DATABASE_URL == "":
            self.DATABASE_URL = (
                f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}"
                f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
            )
        
        # Monta REDIS_URL se não fornecida
        if not self.REDIS_URL or self.REDIS_URL == "":
            password = f":{self.REDIS_PASSWORD}@" if self.REDIS_PASSWORD else ""
            self.REDIS_URL = f"redis://{password}{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"
    
    model_config = {
        "case_sensitive": True,
        "env_file": ".env"
    }


# Instância global das configurações
settings = Settings()
