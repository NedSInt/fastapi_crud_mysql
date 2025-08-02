#!/usr/bin/env python3
"""
Script de teste para demonstrar o uso da API de Produtos.
Execute este script após iniciar a aplicação.
"""

import requests
import json
import time

# Configuração da API
BASE_URL = "http://localhost:8000"
API_URL = f"{BASE_URL}/products"

def print_response(response, title=""):
    """Imprime a resposta da API de forma formatada."""
    print(f"\n{'='*50}")
    if title:
        print(f"📋 {title}")
    print(f"Status: {response.status_code}")
    print(f"URL: {response.url}")
    print("Resposta:")
    try:
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except:
        print(response.text)
    print(f"{'='*50}\n")

def test_api():
    """Executa testes na API."""
    print("🧪 Iniciando testes da API de Produtos...")
    
    # Teste 1: Verificar se a API está rodando
    try:
        response = requests.get(f"{BASE_URL}/health")
        print_response(response, "Health Check")
    except requests.exceptions.ConnectionError:
        print("❌ Erro: API não está rodando. Execute 'python run.py' primeiro.")
        return
    
    # Teste 2: Criar produtos
    products_data = [
        {
            "name": "Smartphone Samsung Galaxy S21",
            "description": "Smartphone com tela de 6.2 polegadas, 128GB de armazenamento",
            "price": 1299.99,
            "stock_quantity": 50
        },
        {
            "name": "Notebook Dell Inspiron",
            "description": "Notebook com processador Intel i5, 8GB RAM, 256GB SSD",
            "price": 2499.99,
            "stock_quantity": 25
        },
        {
            "name": "Fone de Ouvido Sony WH-1000XM4",
            "description": "Fone de ouvido bluetooth com cancelamento de ruído",
            "price": 899.99,
            "stock_quantity": 100
        }
    ]
    
    created_products = []
    for i, product_data in enumerate(products_data, 1):
        response = requests.post(API_URL, json=product_data)
        print_response(response, f"Criando Produto {i}")
        if response.status_code == 201:
            created_products.append(response.json())
    
    # Teste 3: Listar todos os produtos
    response = requests.get(API_URL)
    print_response(response, "Listando Todos os Produtos")
    
    # Teste 4: Buscar produto por ID
    if created_products:
        product_id = created_products[0]["id"]
        response = requests.get(f"{API_URL}/{product_id}")
        print_response(response, f"Buscando Produto ID {product_id}")
    
    # Teste 5: Atualizar produto
    if created_products:
        product_id = created_products[0]["id"]
        update_data = {
            "price": 1199.99,
            "stock_quantity": 45
        }
        response = requests.put(f"{API_URL}/{product_id}", json=update_data)
        print_response(response, f"Atualizando Produto ID {product_id}")
    
    # Teste 6: Buscar produtos por nome
    response = requests.get(f"{API_URL}/search/?name=samsung")
    print_response(response, "Buscando Produtos por Nome (Samsung)")
    
    # Teste 7: Produtos com estoque baixo
    response = requests.get(f"{API_URL}/low-stock/?threshold=30")
    print_response(response, "Produtos com Estoque Baixo (≤30)")
    
    # Teste 8: Estatísticas
    response = requests.get(f"{API_URL}/statistics/")
    print_response(response, "Estatísticas dos Produtos")
    
    # Teste 9: Paginação
    response = requests.get(f"{API_URL}/?skip=0&limit=2")
    print_response(response, "Listando Produtos com Paginação (limite=2)")
    
    print("✅ Testes concluídos!")
    print("📖 Acesse http://localhost:8000/docs para ver a documentação completa")

if __name__ == "__main__":
    test_api() 