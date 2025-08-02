from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ProductBase(BaseModel):
    """Schema base para produtos."""
    name: str = Field(..., min_length=1, max_length=255, description="Nome do produto")
    description: Optional[str] = Field(None, max_length=1000, description="Descrição do produto")
    price: float = Field(..., gt=0, description="Preço do produto")
    stock_quantity: int = Field(0, ge=0, description="Quantidade em estoque")

    class Config:
        """Configuração do Pydantic."""
        json_schema_extra = {
            "example": {
                "name": "Smartphone Samsung Galaxy",
                "description": "Smartphone com tela de 6.1 polegadas e 128GB de armazenamento",
                "price": 1299.99,
                "stock_quantity": 50
            }
        }


class ProductCreate(ProductBase):
    """Schema para criação de produtos."""
    pass


class ProductUpdate(BaseModel):
    """Schema para atualização de produtos."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    price: Optional[float] = Field(None, gt=0)
    stock_quantity: Optional[int] = Field(None, ge=0)

    class Config:
        """Configuração do Pydantic."""
        json_schema_extra = {
            "example": {
                "name": "Smartphone Samsung Galaxy S21",
                "price": 1499.99,
                "stock_quantity": 25
            }
        }


class ProductResponse(ProductBase):
    """Schema para resposta de produtos."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        """Configuração do Pydantic."""
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Smartphone Samsung Galaxy",
                "description": "Smartphone com tela de 6.1 polegadas e 128GB de armazenamento",
                "price": 1299.99,
                "stock_quantity": 50,
                "created_at": "2024-01-15T10:30:00",
                "updated_at": "2024-01-15T10:30:00"
            }
        } 