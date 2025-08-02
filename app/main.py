from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.product_controller import router as product_router
from app.config.database import engine
from app.models.product import Base
import uvicorn


# Criação das tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Criação da aplicação FastAPI
app = FastAPI(
    title="FastAPI CRUD de Produtos",
    description="API REST para gerenciamento de produtos usando FastAPI e MySQL",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuração do CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especifique os domínios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusão dos routers
app.include_router(product_router)


@app.get("/", tags=["root"])
async def root():
    """
    Endpoint raiz da API.
    
    Returns:
        dict: Informações sobre a API
    """
    return {
        "message": "Bem-vindo à API de Produtos!",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["health"])
async def health_check():
    """
    Endpoint de verificação de saúde da API.
    
    Returns:
        dict: Status da API
    """
    return {"status": "healthy", "message": "API funcionando corretamente"}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 