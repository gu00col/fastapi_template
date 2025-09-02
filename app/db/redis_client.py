"""
Cliente Redis para cache e armazenamento de dados temporários.
"""
import json
from typing import Any, Optional, Union
import redis
from redis import Redis

from app.core.config import settings

# Cliente Redis global
redis_client: Optional[Redis] = None

if settings.USE_REDIS:
    try:
        redis_client = redis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True,
            socket_connect_timeout=5,
            socket_timeout=5,
            retry_on_timeout=True
        )
        # Testa a conexão
        redis_client.ping()
    except Exception as e:
        print(f"Erro ao conectar com Redis: {e}")
        redis_client = None


class RedisService:
    """Serviço para operações Redis."""
    
    def __init__(self):
        self.client = redis_client
    
    def is_available(self) -> bool:
        """Verifica se o Redis está disponível."""
        if not self.client:
            return False
        try:
            self.client.ping()
            return True
        except Exception:
            return False
    
    def set(self, key: str, value: Any, expire: Optional[int] = None) -> bool:
        """
        Define um valor no Redis.
        
        Args:
            key: Chave para armazenar
            value: Valor a ser armazenado
            expire: Tempo de expiração em segundos
            
        Returns:
            bool: True se sucesso, False caso contrário
        """
        if not self.client:
            return False
            
        try:
            if isinstance(value, (dict, list)):
                value = json.dumps(value)
            
            result = self.client.set(key, value, ex=expire)
            return bool(result)
        except Exception:
            return False
    
    def get(self, key: str) -> Optional[Any]:
        """
        Obtém um valor do Redis.
        
        Args:
            key: Chave para buscar
            
        Returns:
            Valor armazenado ou None se não encontrado
        """
        if not self.client:
            return None
            
        try:
            value = self.client.get(key)
            if value is None:
                return None
                
            # Tenta decodificar JSON
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return value
        except Exception:
            return None
    
    def delete(self, key: str) -> bool:
        """
        Remove uma chave do Redis.
        
        Args:
            key: Chave para remover
            
        Returns:
            bool: True se removido, False caso contrário
        """
        if not self.client:
            return False
            
        try:
            result = self.client.delete(key)
            return bool(result)
        except Exception:
            return False
    
    def exists(self, key: str) -> bool:
        """
        Verifica se uma chave existe no Redis.
        
        Args:
            key: Chave para verificar
            
        Returns:
            bool: True se existe, False caso contrário
        """
        if not self.client:
            return False
            
        try:
            return bool(self.client.exists(key))
        except Exception:
            return False
    
    def increment(self, key: str, amount: int = 1) -> Optional[int]:
        """
        Incrementa um valor numérico no Redis.
        
        Args:
            key: Chave para incrementar
            amount: Quantidade para incrementar
            
        Returns:
            Novo valor ou None se erro
        """
        if not self.client:
            return None
            
        try:
            return self.client.incrby(key, amount)
        except Exception:
            return None
    
    def expire(self, key: str, seconds: int) -> bool:
        """
        Define tempo de expiração para uma chave.
        
        Args:
            key: Chave para definir expiração
            seconds: Segundos até expirar
            
        Returns:
            bool: True se sucesso, False caso contrário
        """
        if not self.client:
            return False
            
        try:
            return bool(self.client.expire(key, seconds))
        except Exception:
            return False


# Instância global do serviço Redis
redis_service = RedisService()
