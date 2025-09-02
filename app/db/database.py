"""
Configurações de conexão com banco de dados PostgreSQL.
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import Generator

from app.core.config import settings

# Base para os modelos SQLAlchemy
Base = declarative_base()

# Engine do SQLAlchemy (criado apenas se USE_DATABASE for True)
engine = None
SessionLocal = None

if settings.USE_DATABASE:
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
        pool_recycle=300,
        pool_size=10,
        max_overflow=20
    )
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator:
    """
    Dependency para obter sessão do banco de dados.
    
    Yields:
        Session: Sessão do SQLAlchemy
    """
    if not settings.USE_DATABASE:
        yield None
        return
        
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """Cria todas as tabelas do banco de dados."""
    if settings.USE_DATABASE and engine:
        Base.metadata.create_all(bind=engine)
