# 🚀 FastAPI Template

Um template moderno e completo para APIs FastAPI com PostgreSQL, Redis e as melhores práticas de desenvolvimento.

## ✨ Características

- **FastAPI** - Framework web moderno e rápido para Python 3.11+
- **Hypercorn** - Servidor ASGI de alta performance com suporte a HTTP/2
- **PostgreSQL** - Banco de dados relacional robusto (opcional)
- **Redis** - Cache e armazenamento de dados temporários (opcional)
- **SQLAlchemy 2.0** - ORM moderno com suporte a async
- **Pydantic v2** - Validação de dados com type hints
- **Workers configuráveis** - Múltiplos workers via variáveis de ambiente
- **Estrutura modular** - Organização clara e escalável
- **Configuração flexível** - Habilite/desabilite serviços via variáveis de ambiente
- **Healthcheck** - Monitoramento de saúde da aplicação
- **CORS configurado** - Pronto para frontend
- **Logging estruturado** - Logs organizados e informativos
- **Shutdown graceful** - Encerramento seguro da aplicação

## 📁 Estrutura do Projeto

```
fastapi_template/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── api.py          # Router principal da API v1
│   │       └── healthcheck.py  # Endpoints de healthcheck
│   ├── core/
│   │   └── config.py           # Configurações centralizadas
│   ├── db/
│   │   ├── database.py         # Configuração do PostgreSQL
│   │   └── redis_client.py     # Cliente Redis
│   ├── models/
│   │   ├── base.py             # Modelo base SQLAlchemy
│   │   └── user.py             # Modelo de usuário (exemplo)
│   ├── schemas/
│   │   ├── base.py             # Schemas base Pydantic
│   │   ├── healthcheck.py      # Schemas de healthcheck
│   │   └── user.py             # Schemas de usuário
│   └── services/
│       └── healthcheck.py      # Serviço de healthcheck
├── main.py                     # Arquivo principal da aplicação
├── run.py                      # Script para executar com Hypercorn
├── requirements.txt            # Dependências Python
├── .env.example               # Exemplo de variáveis de ambiente
└── README.md                  # Este arquivo
```

## 🛠️ Instalação

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd fastapi_template
```

### 2. Crie um ambiente virtual (Python 3.11+)

```bash
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\\Scripts\\activate  # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:

```env
# Configurações básicas
APP_NAME="Minha API"
DEBUG=true
SECRET_KEY="sua-chave-secreta-aqui"

# Banco de dados (opcional)
USE_DATABASE=true
DATABASE_URL="postgresql://user:password@localhost:5432/mydb"

# Redis (opcional)
USE_REDIS=true
REDIS_URL="redis://localhost:6379/0"
```

## 🚀 Executando a Aplicação

### Modo Recomendado (Hypercorn)

```bash
# Executar com configurações do .env
python run.py
```

### Modo Desenvolvimento

```bash
# Com Hypercorn e auto-reload (DEBUG=true no .env)
python run.py
```

### Modo Produção

```bash
# Hypercorn com múltiplos workers
python run.py
```

### Modo Alternativo (Uvicorn)

```bash
# Instalar uvicorn primeiro
pip install uvicorn[standard]

# Desenvolvimento
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Produção
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

A aplicação estará disponível em: http://localhost:8000

- **Documentação interativa (Swagger)**: http://localhost:8000/api/v1/docs
- **Documentação alternativa (ReDoc)**: http://localhost:8000/api/v1/redoc
- **Healthcheck**: http://localhost:8000/api/v1/healthcheck

## ⚡ Hypercorn vs Uvicorn

### Por que Hypercorn?

- **HTTP/2 Support**: Suporte nativo ao HTTP/2
- **HTTP/3 Support**: Suporte experimental ao HTTP/3
- **WebSockets**: Melhor suporte a WebSockets
- **Performance**: Alta performance em cargas de trabalho intensas
- **Graceful Shutdown**: Encerramento mais elegante da aplicação
- **Signal Handling**: Melhor tratamento de sinais do sistema

### Configurações do Hypercorn

O arquivo `run.py` configura automaticamente o Hypercorn com base nas variáveis de ambiente:

```env
# Configurações do servidor
HOST="0.0.0.0"          # Host para bind
PORT=8000                # Porta do servidor
WORKERS=4                # Número de workers
DEBUG=false              # Auto-reload em desenvolvimento
LOG_LEVEL="INFO"         # Nível de logging

# Configurações de CORS
BACKEND_CORS_ORIGINS=["*"]                    # Permite todas as origens (desenvolvimento)
# BACKEND_CORS_ORIGINS=["http://localhost:3000", "https://meusite.com"]  # Produção
```

### Recursos do run.py

- ✅ **Auto-reload** em modo desenvolvimento
- ✅ **Múltiplos workers** configuráveis
- ✅ **Shutdown graceful** com signal handlers
- ✅ **Logging estruturado** com timestamps
- ✅ **Configuração automática** baseada no ambiente
- ✅ **Compatibilidade** com Windows e Unix/Linux

## 🔧 Configurações

### Variáveis de Ambiente Principais

| Variável | Descrição | Padrão | Obrigatória |
|----------|-----------|--------|-------------|
| `APP_NAME` | Nome da aplicação | "FastAPI Template" | Não |
| `DEBUG` | Modo debug | false | Não |
| `SECRET_KEY` | Chave secreta | - | Sim |
| `HOST` | Host do servidor | "0.0.0.0" | Não |
| `PORT` | Porta do servidor | 8000 | Não |
| `WORKERS` | Número de workers | 4 | Não |
| `USE_DATABASE` | Habilitar PostgreSQL | true | Não |
| `USE_REDIS` | Habilitar Redis | true | Não |
| `DATABASE_URL` | URL do banco PostgreSQL | - | Se USE_DATABASE=true |
| `REDIS_URL` | URL do Redis | - | Se USE_REDIS=true |

### Configurações de Banco de Dados

```env
# Habilitar/desabilitar uso do banco
USE_DATABASE=true

# Configuração via URL completa
DATABASE_URL="postgresql://user:password@localhost:5432/mydb"

# Ou configuração individual
DB_HOST="localhost"
DB_PORT=5432
DB_USER="user"
DB_PASSWORD="password"
DB_NAME="mydb"
```

### Configurações de Redis

```env
# Habilitar/desabilitar uso do Redis
USE_REDIS=true

# Configuração via URL completa
REDIS_URL="redis://localhost:6379/0"

# Ou configuração individual
REDIS_HOST="localhost"
REDIS_PORT=6379
REDIS_DB=0
REDIS_PASSWORD=""
```

### Configurações de CORS

```env
# Desenvolvimento - permite todas as origens
BACKEND_CORS_ORIGINS=["*"]

# Produção - apenas origens específicas
BACKEND_CORS_ORIGINS=["https://meusite.com", "https://app.meusite.com"]

# Desenvolvimento local com múltiplas portas
BACKEND_CORS_ORIGINS=["http://localhost:3000", "http://localhost:8080", "http://localhost:5173"]

# Formato alternativo (string separada por vírgulas)
BACKEND_CORS_ORIGINS="http://localhost:3000,https://meusite.com"
```

## 🐘 PostgreSQL

### Configuração Local

1. **Instale o PostgreSQL**:
```bash
# Ubuntu/Debian
sudo apt install postgresql postgresql-contrib

# macOS
brew install postgresql

# Windows
# Baixe do site oficial: https://www.postgresql.org/download/
```

2. **Crie o banco de dados**:
```bash
sudo -u postgres psql
CREATE DATABASE fastapi_db;
CREATE USER fastapi_user WITH PASSWORD 'senha123';
GRANT ALL PRIVILEGES ON DATABASE fastapi_db TO fastapi_user;
\\q
```

3. **Configure no .env**:
```env
USE_DATABASE=true
DATABASE_URL="postgresql://fastapi_user:senha123@localhost:5432/fastapi_db"
```

### Exemplo de Uso com SQLAlchemy

```python
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user import User

# Em um endpoint FastAPI
@app.get("/users/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    if not db:  # Banco desabilitado
        return {"error": "Database not available"}
    
    user = db.query(User).filter(User.id == user_id).first()
    return user
```

## 🔴 Redis

### Configuração Local

1. **Instale o Redis**:
```bash
# Ubuntu/Debian
sudo apt install redis-server

# macOS
brew install redis

# Windows
# Use Docker ou WSL
```

2. **Inicie o serviço**:
```bash
# Linux
sudo systemctl start redis-server

# macOS
brew services start redis

# Docker
docker run -d -p 6379:6379 redis:alpine
```

3. **Configure no .env**:
```env
USE_REDIS=true
REDIS_URL="redis://localhost:6379/0"
```

### Exemplo de Uso com Redis

```python
from app.db.redis_client import redis_service

# Cache de dados
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    # Tenta buscar no cache
    cache_key = f"user:{user_id}"
    cached_user = redis_service.get(cache_key)
    
    if cached_user:
        return cached_user
    
    # Busca no banco e armazena no cache
    user = get_user_from_database(user_id)
    redis_service.set(cache_key, user, expire=300)  # 5 minutos
    
    return user

# Contador de requisições
@app.get("/stats")
async def get_stats():
    count = redis_service.increment("api_requests")
    return {"total_requests": count}
```

## 🏥 Healthcheck

O template inclui endpoints completos de healthcheck:

### Endpoints Disponíveis

- `GET /api/v1/healthcheck` - Status completo da aplicação
- `GET /api/v1/health` - Alias para healthcheck
- `GET /api/v1/ping` - Ping simples

### Exemplo de Resposta

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "environment": "development",
  "timestamp": "2024-01-15T10:30:00.000Z",
  "services": {
    "database": false,
    "redis": false
  },
  "uptime": "2h 15m 30s"
}
```

### Status dos Serviços

- `true`: Serviço habilitado e funcionando
- `false`: Serviço desabilitado ou com falha
- Status geral `"healthy"`: Todos os serviços **habilitados** estão funcionando
- Status geral `"unhealthy"`: Pelo menos um serviço habilitado está com falha

**Exemplos:**
```json
// Todos desabilitados = healthy
{"status": "healthy", "services": {"database": false, "redis": false}}

// Database habilitado e funcionando = healthy  
{"status": "healthy", "services": {"database": true, "redis": false}}

// Database habilitado mas com falha = unhealthy
{"status": "unhealthy", "services": {"database": false, "redis": false}}
```

### Monitoramento

```bash
# Verificação simples
curl http://localhost:8000/api/v1/ping

# Verificação completa
curl http://localhost:8000/api/v1/healthcheck

# Com jq para formatação
curl -s http://localhost:8000/api/v1/healthcheck | jq
```



## 🔒 Segurança

### Configurações Recomendadas

```env
# Produção
DEBUG=false
SECRET_KEY="chave-super-secreta-com-pelo-menos-32-caracteres"

# CORS restritivo
BACKEND_CORS_ORIGINS=["https://meusite.com"]

# Rate limiting
RATE_LIMIT_ENABLED=true
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_PERIOD=60
```

### Boas Práticas

1. **Nunca commitar** arquivos `.env` com dados sensíveis
2. **Use HTTPS** em produção
3. **Configure CORS** adequadamente
4. **Use variáveis de ambiente** para configurações sensíveis
5. **Mantenha dependências atualizadas**

## 📚 Extensões Recomendadas

### Autenticação JWT

```python
# app/core/security.py
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm="HS256")
```



## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🆘 Suporte

Se você encontrar algum problema ou tiver dúvidas:

1. Verifique a [documentação](#-instalação)
2. Consulte os [exemplos de uso](#-exemplo-de-uso-com-redis)
3. Abra uma [issue](https://github.com/seu-usuario/fastapi-template/issues)

---

⭐ Se este template foi útil para você, considere dar uma estrela no repositório!
