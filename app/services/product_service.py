from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from fastapi import HTTPException, status


class ProductService:
    """
    Serviço de Produtos contendo a lógica de negócio.
    Segue o princípio de responsabilidade única.
    """
    
    def __init__(self, db: Session):
        """Inicializa o serviço com uma sessão do banco."""
        self.repository = ProductRepository(db)

    def create_product(self, product_data: ProductCreate) -> ProductResponse:
        """
        Cria um novo produto aplicando regras de negócio.
        
        Args:
            product_data: Dados do produto
            
        Returns:
            ProductResponse: Produto criado
            
        Raises:
            HTTPException: Se houver erro na validação
        """
        try:
            # Validações de negócio
            if product_data.price <= 0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="O preço deve ser maior que zero"
                )
            
            if product_data.stock_quantity < 0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="A quantidade em estoque não pode ser negativa"
                )

            product = self.repository.create(product_data)
            return ProductResponse.from_orm(product)
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Erro ao criar produto: {str(e)}"
            )

    def get_product_by_id(self, product_id: int) -> ProductResponse:
        """
        Busca um produto pelo ID.
        
        Args:
            product_id: ID do produto
            
        Returns:
            ProductResponse: Produto encontrado
            
        Raises:
            HTTPException: Se o produto não for encontrado
        """
        product = self.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Produto com ID {product_id} não encontrado"
            )
        return ProductResponse.from_orm(product)

    def get_all_products(self, skip: int = 0, limit: int = 100) -> List[ProductResponse]:
        """
        Busca todos os produtos com paginação.
        
        Args:
            skip: Número de registros para pular
            limit: Número máximo de registros a retornar
            
        Returns:
            List[ProductResponse]: Lista de produtos
        """
        products = self.repository.get_all(skip=skip, limit=limit)
        return [ProductResponse.from_orm(product) for product in products]

    def update_product(self, product_id: int, product_data: ProductUpdate) -> ProductResponse:
        """
        Atualiza um produto existente.
        
        Args:
            product_id: ID do produto
            product_data: Novos dados do produto
            
        Returns:
            ProductResponse: Produto atualizado
            
        Raises:
            HTTPException: Se o produto não for encontrado ou houver erro de validação
        """
        # Validações de negócio
        if product_data.price is not None and product_data.price <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O preço deve ser maior que zero"
            )
        
        if product_data.stock_quantity is not None and product_data.stock_quantity < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A quantidade em estoque não pode ser negativa"
            )

        product = self.repository.update(product_id, product_data)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Produto com ID {product_id} não encontrado"
            )
        return ProductResponse.from_orm(product)

    def delete_product(self, product_id: int) -> dict:
        """
        Remove um produto.
        
        Args:
            product_id: ID do produto
            
        Returns:
            dict: Mensagem de confirmação
            
        Raises:
            HTTPException: Se o produto não for encontrado
        """
        success = self.repository.delete(product_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Produto com ID {product_id} não encontrado"
            )
        return {"message": f"Produto com ID {product_id} removido com sucesso"}

    def search_products_by_name(self, name: str, skip: int = 0, limit: int = 100) -> List[ProductResponse]:
        """
        Busca produtos por nome.
        
        Args:
            name: Nome ou parte do nome do produto
            skip: Número de registros para pular
            limit: Número máximo de registros a retornar
            
        Returns:
            List[ProductResponse]: Lista de produtos encontrados
        """
        products = self.repository.search_by_name(name, skip=skip, limit=limit)
        return [ProductResponse.from_orm(product) for product in products]

    def get_low_stock_products(self, threshold: int = 10) -> List[ProductResponse]:
        """
        Busca produtos com estoque baixo.
        
        Args:
            threshold: Limite mínimo de estoque
            
        Returns:
            List[ProductResponse]: Lista de produtos com estoque baixo
        """
        products = self.repository.get_low_stock_products(threshold)
        return [ProductResponse.from_orm(product) for product in products]

    def get_products_statistics(self) -> dict:
        """
        Retorna estatísticas dos produtos.
        
        Returns:
            dict: Estatísticas dos produtos
        """
        total_products = self.repository.count_total()
        low_stock_products = len(self.repository.get_low_stock_products())
        
        return {
            "total_products": total_products,
            "low_stock_products": low_stock_products,
            "low_stock_threshold": 10
        } 