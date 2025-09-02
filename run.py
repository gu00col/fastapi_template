#!/usr/bin/env python3
"""
Script para executar a aplicação FastAPI com Hypercorn.
"""
import asyncio
import logging
import signal
import sys
from pathlib import Path

from hypercorn.config import Config
from hypercorn.asyncio import serve

from app.core.config import settings

# Configuração de logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL.upper()),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)


def create_hypercorn_config() -> Config:
    """
    Cria a configuração do Hypercorn baseada nas variáveis de ambiente.
    
    Returns:
        Config: Configuração do Hypercorn
    """
    config = Config()
    
    # Configurações básicas do servidor
    config.bind = [f"{settings.HOST}:{settings.PORT}"]
    config.workers = settings.WORKERS
    
    # Configurações de logging
    config.loglevel = settings.LOG_LEVEL.lower()
    config.access_log_format = (
        "%(h)s %(l)s %(u)s %(t)s \"%(r)s\" %(s)s %(b)s \"%(f)s\" \"%(a)s\" %(D)s"
    )
    
    # Configurações de desenvolvimento vs produção
    if settings.DEBUG:
        config.use_reloader = True
        config.reload_paths = [Path.cwd()]
        config.reload_includes = ["*.py"]
        logger.info("Modo de desenvolvimento ativo - auto-reload habilitado")
    else:
        config.use_reloader = False
        # Configurações de produção
        config.worker_class = "asyncio"
        config.max_requests = 1000
        config.max_requests_jitter = 100
        config.keepalive_timeout = 5
        config.graceful_timeout = 30
        
    # Configurações de SSL (se necessário)
    # config.certfile = "path/to/cert.pem"
    # config.keyfile = "path/to/key.pem"
    
    return config


async def shutdown_handler(signal_received, loop):
    """
    Handler para shutdown graceful da aplicação.
    
    Args:
        signal_received: Sinal recebido
        loop: Event loop asyncio
    """
    logger.info(f"Recebido sinal {signal_received.name}. Iniciando shutdown...")
    
    # Cancela todas as tasks pendentes
    tasks = [task for task in asyncio.all_tasks() if task is not asyncio.current_task()]
    
    if tasks:
        logger.info(f"Cancelando {len(tasks)} tasks pendentes...")
        for task in tasks:
            task.cancel()
        
        await asyncio.gather(*tasks, return_exceptions=True)
        logger.info("Tasks canceladas com sucesso")
    
    loop.stop()
    logger.info("Shutdown concluído")


def setup_signal_handlers(loop):
    """
    Configura handlers para sinais de sistema.
    
    Args:
        loop: Event loop asyncio
    """
    if sys.platform != "win32":
        # Unix/Linux signal handlers
        for sig in (signal.SIGTERM, signal.SIGINT):
            loop.add_signal_handler(
                sig,
                lambda s=sig: asyncio.create_task(shutdown_handler(s, loop))
            )
    else:
        # Windows signal handlers
        signal.signal(signal.SIGINT, lambda s, f: asyncio.create_task(shutdown_handler(s, loop)))


async def main():
    """Função principal para executar o servidor Hypercorn."""
    logger.info("Iniciando aplicação FastAPI com Hypercorn...")
    logger.info(f"Aplicação: {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"Ambiente: {settings.ENVIRONMENT}")
    logger.info(f"Debug: {settings.DEBUG}")
    logger.info(f"Host: {settings.HOST}")
    logger.info(f"Porta: {settings.PORT}")
    logger.info(f"Workers: {settings.WORKERS}")
    
    # Importa a aplicação FastAPI
    try:
        from main import app
        logger.info("Aplicação FastAPI carregada com sucesso")
    except ImportError as e:
        logger.error(f"Erro ao importar aplicação: {e}")
        sys.exit(1)
    
    # Cria configuração do Hypercorn
    config = create_hypercorn_config()
    
    # Configura signal handlers
    loop = asyncio.get_event_loop()
    setup_signal_handlers(loop)
    
    try:
        # Inicia o servidor
        logger.info("Iniciando servidor Hypercorn...")
        await serve(app, config)
    except KeyboardInterrupt:
        logger.info("Shutdown solicitado pelo usuário")
    except Exception as e:
        logger.error(f"Erro ao executar servidor: {e}")
        sys.exit(1)


def run_server():
    """
    Executa o servidor de forma síncrona.
    Útil para compatibilidade com diferentes versões do Python.
    """
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Aplicação interrompida pelo usuário")
    except Exception as e:
        logger.error(f"Erro fatal: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Verifica versão do Python
    if sys.version_info < (3, 11):
        logger.error("Python 3.11+ é necessário para executar esta aplicação")
        sys.exit(1)
    
    # Informações de inicialização
    print("🚀 FastAPI Template com Hypercorn")
    print("=" * 50)
    print(f"Python: {sys.version}")
    print(f"Aplicação: {settings.APP_NAME} v{settings.APP_VERSION}")
    print(f"Ambiente: {settings.ENVIRONMENT}")
    print(f"URL: http://{settings.HOST}:{settings.PORT}")
    print(f"Documentação: http://{settings.HOST}:{settings.PORT}{settings.API_V1_STR}/docs")
    print(f"Healthcheck: http://{settings.HOST}:{settings.PORT}{settings.API_V1_STR}/healthcheck")
    print("=" * 50)
    print()
    
    # Executa o servidor
    run_server()
