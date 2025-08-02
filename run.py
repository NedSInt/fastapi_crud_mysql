#!/usr/bin/env python3
"""
Script para executar a aplicação FastAPI CRUD de Produtos.
"""

import uvicorn
import os
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def main():
    """Função principal para executar a aplicação."""
    print("🚀 Iniciando FastAPI CRUD de Produtos...")
    print("📖 Documentação disponível em: http://localhost:8000/docs")
    print("🔍 ReDoc disponível em: http://localhost:8000/redoc")
    print("🏥 Health check: http://localhost:8000/health")
    print("=" * 50)
    
    # Configurações do servidor
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    # Executa o servidor
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main() 