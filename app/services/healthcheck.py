"""
Serviço para verificação de saúde da aplicação.
"""
import time
from datetime import datetime
from typing import Dict

from app.core.config import settings
from app.db.database import engine
from app.db.redis_client import redis_service
from app.schemas.healthcheck import HealthCheckResponse, ServiceStatus

# Timestamp de início da aplicação
start_time = time.time()


class HealthCheckService:
    """Serviço para verificação de saúde da aplicação."""
    
    @staticmethod
    def check_database() -> bool:
        """
        Verifica se o banco de dados está disponível.
        
        Returns:
            bool: True se disponível ou desabilitado, False se habilitado mas inacessível
        """
        if not settings.USE_DATABASE:
            return False  # Serviço desabilitado
            
        try:
            if engine:
                connection = engine.connect()
                connection.execute("SELECT 1")
                connection.close()
                return True
            return False
        except Exception:
            return False
    
    @staticmethod
    def check_redis() -> bool:
        """
        Verifica se o Redis está disponível.
        
        Returns:
            bool: True se disponível, False se desabilitado ou inacessível
        """
        if not settings.USE_REDIS:
            return False  # Serviço desabilitado
            
        return redis_service.is_available()
    
    @staticmethod
    def get_uptime() -> str:
        """
        Calcula o tempo de atividade da aplicação.
        
        Returns:
            str: Tempo de atividade formatado
        """
        uptime_seconds = int(time.time() - start_time)
        
        days = uptime_seconds // 86400
        hours = (uptime_seconds % 86400) // 3600
        minutes = (uptime_seconds % 3600) // 60
        seconds = uptime_seconds % 60
        
        if days > 0:
            return f"{days}d {hours}h {minutes}m {seconds}s"
        elif hours > 0:
            return f"{hours}h {minutes}m {seconds}s"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
    
    @classmethod
    def get_health_status(cls) -> HealthCheckResponse:
        """
        Obtém o status completo de saúde da aplicação.
        
        Returns:
            HealthCheckResponse: Status completo da aplicação
        """
        # Verifica status dos serviços
        database_status = cls.check_database()
        redis_status = cls.check_redis()
        
        # Determina status geral
        services_status = {
            "database": database_status,
            "redis": redis_status
        }
        
        # Status geral é "healthy" apenas se todos os serviços habilitados estão funcionando
        overall_status = "healthy"
        if settings.USE_DATABASE and not database_status:
            overall_status = "unhealthy"
        if settings.USE_REDIS and not redis_status:
            overall_status = "unhealthy"
        
        return HealthCheckResponse(
            status=overall_status,
            version=settings.APP_VERSION,
            environment=settings.ENVIRONMENT,
            timestamp=datetime.utcnow().isoformat(),
            services=services_status,
            uptime=cls.get_uptime()
        )
    
    @classmethod
    def get_service_statuses(cls) -> Dict[str, ServiceStatus]:
        """
        Obtém status detalhado de todos os serviços.
        
        Returns:
            Dict[str, ServiceStatus]: Status detalhado dos serviços
        """
        statuses = {}
        
        # Status do banco de dados
        if settings.USE_DATABASE:
            db_status = cls.check_database()
            statuses["database"] = ServiceStatus(
                name="PostgreSQL Database",
                status=db_status,
                message="Connected" if db_status else "Connection failed"
            )
        else:
            statuses["database"] = ServiceStatus(
                name="PostgreSQL Database",
                status=False,
                message="Disabled in configuration"
            )
        
        # Status do Redis
        if settings.USE_REDIS:
            redis_status = cls.check_redis()
            statuses["redis"] = ServiceStatus(
                name="Redis Cache",
                status=redis_status,
                message="Connected" if redis_status else "Connection failed"
            )
        else:
            statuses["redis"] = ServiceStatus(
                name="Redis Cache",
                status=False,
                message="Disabled in configuration"
            )
        
        return statuses
