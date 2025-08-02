from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


class ProductRepository:
    """
    Repositório de Produtos seguindo o padrão Repository.
    Encapsula toda a lógica de acesso aos dados.
    """
    
    def __init__(self, db: Session):
        """Inicializa o repositório com uma sessão do banco."""
        self.db = db

    def create(self, product_data: ProductCreate) -> Product:
        """
        Cria um novo produto no banco de dados.
        
        Args:
            product_data: Dados do produto a ser criado
            
        Returns:
            Product: Produto criado
        """
        product = Product(
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            stock_quantity=product_data.stock_quantity
        )
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_by_id(self, product_id: int) -> Optional[Product]:
        """
        Busca um produto pelo ID.
        
        Args:
            product_id: ID do produto
            
        Returns:
            Optional[Product]: Produto encontrado ou None
        """
        return self.db.query(Product).filter(Product.id == product_id).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Product]:
        """
        Busca todos os produtos com paginação.
        
        Args:
            skip: Número de registros para pular
            limit: Número máximo de registros a retornar
            
        Returns:
            List[Product]: Lista de produtos
        """
        return self.db.query(Product).offset(skip).limit(limit).all()

    def update(self, product_id: int, product_data: ProductUpdate) -> Optional[Product]:
        """
        Atualiza um produto existente.
        
        Args:
            product_id: ID do produto a ser atualizado
            product_data: Novos dados do produto
            
        Returns:
            Optional[Product]: Produto atualizado ou None se não encontrado
        """
        product = self.get_by_id(product_id)
        if not product:
            return None

        # Atualiza apenas os campos fornecidos
        update_data = product_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(product, field, value)

        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product_id: int) -> bool:
        """
        Remove um produto do banco de dados.
        
        Args:
            product_id: ID do produto a ser removido
            
        Returns:
            bool: True se removido com sucesso, False caso contrário
        """
        product = self.get_by_id(product_id)
        if not product:
            return False

        self.db.delete(product)
        self.db.commit()
        return True

    def search_by_name(self, name: str, skip: int = 0, limit: int = 100) -> List[Product]:
        """
        Busca produtos por nome (busca parcial).
        
        Args:
            name: Nome ou parte do nome do produto
            skip: Número de registros para pular
            limit: Número máximo de registros a retornar
            
        Returns:
            List[Product]: Lista de produtos encontrados
        """
        return self.db.query(Product).filter(
            Product.name.ilike(f"%{name}%")
        ).offset(skip).limit(limit).all()

    def get_low_stock_products(self, threshold: int = 10) -> List[Product]:
        """
        Busca produtos com estoque baixo.
        
        Args:
            threshold: Limite mínimo de estoque
            
        Returns:
            List[Product]: Lista de produtos com estoque baixo
        """
        return self.db.query(Product).filter(
            Product.stock_quantity <= threshold
        ).all()

    def count_total(self) -> int:
        """
        Retorna o número total de produtos.
        
        Returns:
            int: Total de produtos
        """
        return self.db.query(Product).count() 