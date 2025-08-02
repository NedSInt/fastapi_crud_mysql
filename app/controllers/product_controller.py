from typing import List
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.services.product_service import ProductService
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse


# Criação do router para produtos
router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db)
) -> ProductResponse:
    """
    Cria um novo produto.
    
    Args:
        product_data: Dados do produto a ser criado
        db: Sessão do banco de dados
        
    Returns:
        ProductResponse: Produto criado
    """
    service = ProductService(db)
    return service.create_product(product_data)


@router.get("/", response_model=List[ProductResponse])
async def get_products(
    skip: int = Query(0, ge=0, description="Número de registros para pular"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    db: Session = Depends(get_db)
) -> List[ProductResponse]:
    """
    Lista todos os produtos com paginação.
    
    Args:
        skip: Número de registros para pular
        limit: Número máximo de registros
        db: Sessão do banco de dados
        
    Returns:
        List[ProductResponse]: Lista de produtos
    """
    service = ProductService(db)
    return service.get_all_products(skip=skip, limit=limit)


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    db: Session = Depends(get_db)
) -> ProductResponse:
    """
    Busca um produto específico pelo ID.
    
    Args:
        product_id: ID do produto
        db: Sessão do banco de dados
        
    Returns:
        ProductResponse: Produto encontrado
    """
    service = ProductService(db)
    return service.get_product_by_id(product_id)


@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db)
) -> ProductResponse:
    """
    Atualiza um produto existente.
    
    Args:
        product_id: ID do produto
        product_data: Novos dados do produto
        db: Sessão do banco de dados
        
    Returns:
        ProductResponse: Produto atualizado
    """
    service = ProductService(db)
    return service.update_product(product_id, product_data)


@router.delete("/{product_id}", status_code=status.HTTP_200_OK)
async def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
) -> dict:
    """
    Remove um produto.
    
    Args:
        product_id: ID do produto
        db: Sessão do banco de dados
        
    Returns:
        dict: Mensagem de confirmação
    """
    service = ProductService(db)
    return service.delete_product(product_id)


@router.get("/search/", response_model=List[ProductResponse])
async def search_products(
    name: str = Query(..., min_length=1, description="Nome ou parte do nome do produto"),
    skip: int = Query(0, ge=0, description="Número de registros para pular"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    db: Session = Depends(get_db)
) -> List[ProductResponse]:
    """
    Busca produtos por nome.
    
    Args:
        name: Nome ou parte do nome do produto
        skip: Número de registros para pular
        limit: Número máximo de registros
        db: Sessão do banco de dados
        
    Returns:
        List[ProductResponse]: Lista de produtos encontrados
    """
    service = ProductService(db)
    return service.search_products_by_name(name, skip=skip, limit=limit)


@router.get("/low-stock/", response_model=List[ProductResponse])
async def get_low_stock_products(
    threshold: int = Query(10, ge=0, description="Limite mínimo de estoque"),
    db: Session = Depends(get_db)
) -> List[ProductResponse]:
    """
    Busca produtos com estoque baixo.
    
    Args:
        threshold: Limite mínimo de estoque
        db: Sessão do banco de dados
        
    Returns:
        List[ProductResponse]: Lista de produtos com estoque baixo
    """
    service = ProductService(db)
    return service.get_low_stock_products(threshold)


@router.get("/statistics/")
async def get_products_statistics(
    db: Session = Depends(get_db)
) -> dict:
    """
    Retorna estatísticas dos produtos.
    
    Args:
        db: Sessão do banco de dados
        
    Returns:
        dict: Estatísticas dos produtos
    """
    service = ProductService(db)
    return service.get_products_statistics() 