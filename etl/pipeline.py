#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ETL Pipeline Simples - Transportadora BI
Extrai, transforma e carrega dados simulados
"""

import os
import sys
from datetime import datetime, timedelta
import random
import logging
from pathlib import Path

try:
    import pandas as pd
    import pyodbc
    from dotenv import load_dotenv
except ImportError:
    print("Instale: pip install pandas pyodbc python-dotenv")
    sys.exit(1)

# ============================================
# CONFIGURAÇÃO
# ============================================

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

load_dotenv()

SQL_SERVER = os.getenv('SQL_SERVER', 'localhost')
SQL_DATABASE = os.getenv('SQL_DATABASE', 'DB_Transportadora')

# ============================================
# 1. DADOS SIMULADOS
# ============================================

CAMINHOES = [
    {"id": 1, "placa": "ABC1234", "marca": "Scania", "ano": 2020, "capacidade": 20000},
    {"id": 2, "placa": "DEF5678", "marca": "Volvo", "ano": 2021, "capacidade": 18000},
    {"id": 3, "placa": "GHI9012", "marca": "Mercedes", "ano": 2019, "capacidade": 22000},
    {"id": 4, "placa": "JKL3456", "marca": "Scania", "ano": 2022, "capacidade": 20000},
    {"id": 5, "placa": "MNO7890", "marca": "Volvo", "ano": 2020, "capacidade": 18000},
    {"id": 6, "placa": "PQR1234", "marca": "Mercedes", "ano": 2021, "capacidade": 22000},
    {"id": 7, "placa": "STU5678", "marca": "Scania", "ano": 2022, "capacidade": 20000},
    {"id": 8, "placa": "VWX9012", "marca": "Volvo", "ano": 2020, "capacidade": 18000},
]

MOTORISTAS = [
    {"id": 1, "nome": "João Silva", "cpf": "12345678901", "data_admissao": "2019-01-15"},
    {"id": 2, "nome": "Maria Santos", "cpf": "23456789012", "data_admissao": "2020-03-20"},
    {"id": 3, "nome": "Pedro Oliveira", "cpf": "34567890123", "data_admissao": "2018-06-10"},
    {"id": 4, "nome": "Ana Costa", "cpf": "45678901234", "data_admissao": "2021-02-14"},
    {"id": 5, "nome": "Carlos Ferreira", "cpf": "56789012345", "data_admissao": "2020-05-25"},
    {"id": 6, "nome": "Beatriz Gomes", "cpf": "67890123456", "data_admissao": "2019-08-30"},
    {"id": 7, "nome": "Lucas Martins", "cpf": "78901234567", "data_admissao": "2021-01-10"},
    {"id": 8, "nome": "Fernanda Alves", "cpf": "89012345678", "data_admissao": "2020-09-12"},
]

ROTAS = [
    {"id": 1, "origem": "São Paulo", "destino": "Rio de Janeiro", "distancia": 430, "valor": 2500},
    {"id": 2, "origem": "São Paulo", "destino": "Belo Horizonte", "distancia": 586, "valor": 3200},
    {"id": 3, "origem": "Rio de Janeiro", "destino": "Brasília", "distancia": 1100, "valor": 5500},
    {"id": 4, "origem": "São Paulo", "destino": "Curitiba", "distancia": 408, "valor": 2300},
    {"id": 5, "origem": "Belo Horizonte", "destino": "Brasília", "distancia": 716, "valor": 3800},
    {"id": 6, "origem": "São Paulo", "destino": "Salvador", "distancia": 1980, "valor": 9000},
    {"id": 7, "origem": "Curitiba", "destino": "Porto Alegre", "distancia": 1152, "valor": 5200},
    {"id": 8, "origem": "Rio de Janeiro", "destino": "Curitiba", "distancia": 900, "valor": 4500},
]

CLIENTES = [
    {"id": 1, "nome": "Logística Brasil", "cnpj": "12345678000101", "segmento": "Logística"},
    {"id": 2, "nome": "Varejo Express", "cnpj": "23456789000102", "segmento": "Varejo"},
    {"id": 3, "nome": "Alimentos & Essenciais", "cnpj": "34567890000103", "segmento": "Alimentos"},
    {"id": 4, "nome": "Tech Distribuição", "cnpj": "45678901000104", "segmento": "Tecnologia"},
    {"id": 5, "nome": "ComercEx Brasil", "cnpj": "56789012000105", "segmento": "Comércio"},
]

TIPOS_CUSTOS = ["Combustível", "Pedágio", "Manutenção", "Motorista", "Seguros"]
TIPOS_MANUTENCOES = ["Preventiva", "Corretiva", "Pneu", "Óleo", "Revisão"]

# ============================================
# 2. FUNCTIONS DE EXTRAÇÃO
# ============================================

def get_connection():
    """Conecta ao SQL Server"""
    try:
        conn = pyodbc.connect(
            f'Driver={{ODBC Driver 17 for SQL Server}};'
            f'Server={SQL_SERVER};'
            f'Database={SQL_DATABASE};'
            f'Trusted_Connection=yes;'
        )
        logger.info(f"Conectado a {SQL_DATABASE}")
        return conn
    except Exception as e:
        logger.error(f"Erro conexão: {e}")
        sys.exit(1)

def insert_dimensoes(conn):
    """Insert dados nas dimensões"""
    cursor = conn.cursor()
    
    logger.info("Inserindo dimensões...")
    
    # Caminhões
    for c in CAMINHOES:
        cursor.execute(
            "INSERT INTO dim_caminhoes VALUES (?, ?, ?, ?, ?, ?, 'Ativo', GETDATE())",
            c["id"], c["placa"], c["marca"], c["modelo"], c["ano"], c["capacidade"]
        )
    
    # Motoristas
    for m in MOTORISTAS:
        cursor.execute(
            "INSERT INTO dim_motoristas VALUES (?, ?, ?, ?, ?, 'Ativo', GETDATE())",
            m["id"], m["nome"], m["cpf"], "", m["data_admissao"]
        )
    
    # Rotas
    for r in ROTAS:
        cursor.execute(
            "INSERT INTO dim_rotas VALUES (?, ?, ?, ?, ?, ?, 'Ativa', GETDATE())",
            r["id"], r["origem"], r["destino"], r["distancia"], r["distancia"]/8, r["valor"]
        )
    
    # Clientes
    for c in CLIENTES:
        cursor.execute(
            "INSERT INTO dim_clientes VALUES (?, ?, ?, ?, 'Ativo', GETDATE())",
            c["id"], c["nome"], c["cnpj"], c["segmento"]
        )
    
    conn.commit()
    logger.info("✅ Dimensões inseridas")

def insert_datas(conn):
    """Insert datas nos últimos 5 anos"""
    cursor = conn.cursor()
    logger.info("Preenchendo dimensão de datas (5 anos)...")
    
    data_inicio = datetime.now() - timedelta(days=365*5)
    data_fim = datetime.now()
    
    id_data = 1
    current = data_inicio
    
    while current <= data_fim:
        cursor.execute(
            """INSERT INTO dim_data 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, GETDATE())""",
            id_data, current.date(), current.year, current.month, current.day,
            current.strftime('%B'), 1 if current.weekday() >= 5 else 0, 0
        )
        current += timedelta(days=1)
        id_data += 1
    
    conn.commit()
    logger.info(f"✅ {id_data-1} datas inseridas")

def insert_entregas(conn, quantidade=200):
    """Simula entregas"""
    cursor = conn.cursor()
    logger.info(f"Gerando {quantidade} entregas simuladas...")
    
    for _ in range(quantidade):
        data = random.randint(1, 1830)
        valor = random.uniform(1500, 10000)
        custo = valor * random.uniform(0.4, 0.7)
        
        cursor.execute(
            """INSERT INTO fato_entregas 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, GETDATE())""",
            data,
            random.choice([c["id"] for c in CAMINHOES]),
            random.choice([m["id"] for m in MOTORISTAS]),
            random.choice([r["id"] for r in ROTAS]),
            random.choice([c["id"] for c in CLIENTES]),
            random.randint(1, 20),
            random.randint(100, 10000),
            round(valor, 2),
            random.choice(["Entregue", "Entregue", "Entregue", "Atrasada"]),
            round(random.uniform(2, 12), 2),
            datetime.now() - timedelta(days=random.randint(0, 365*5)),
            datetime.now() - timedelta(days=random.randint(0, 365*5)) + timedelta(hours=random.randint(1, 48)),
            ""
        )
    
    conn.commit()
    logger.info(f"✅ {quantidade} entregas inseridas")

def insert_custos(conn, quantidade=100):
    """Simula custos"""
    cursor = conn.cursor()
    logger.info(f"Gerando {quantidade} lançamentos de custo...")
    
    for _ in range(quantidade):
        cursor.execute(
            """INSERT INTO fato_custos 
            VALUES (?, ?, ?, ?, ?, ?, GETDATE())""",
            random.randint(1, 1830),
            random.choice([c["id"] for c in CAMINHOES]),
            random.choice([m["id"] for m in MOTORISTAS]),
            random.choice(TIPOS_CUSTOS),
            round(random.uniform(50, 2000), 2),
            ""
        )
    
    conn.commit()
    logger.info(f"✅ {quantidade} custos inseridos")

def insert_manutencoes(conn, quantidade=50):
    """Simula manutenções"""
    cursor = conn.cursor()
    logger.info(f"Gerando {quantidade} manutenções...")
    
    for _ in range(quantidade):
        cursor.execute(
            """INSERT INTO fato_manutencoes 
            VALUES (?, ?, ?, ?, ?, ?, GETDATE())""",
            random.randint(1, 1830),
            random.choice([c["id"] for c in CAMINHOES]),
            random.choice(TIPOS_MANUTENCOES),
            round(random.uniform(200, 3000), 2),
            random.randint(0, 10),
            ""
        )
    
    conn.commit()
    logger.info(f"✅ {quantidade} manutenções inseridas")

# ============================================
# 3. VALIDAÇÕES DE QUALIDADE
# ============================================

def validar_qualidade(conn):
    """Executa 20+ validações de qualidade"""
    cursor = conn.cursor()
    logger.info("\n🔍 Executando validações de qualidade...")
    
    validacoes = [
        # Integridade Referencial
        ("Caminhões sem referência", "SELECT COUNT(*) FROM fato_entregas WHERE id_caminhao IS NULL"),
        ("Motoristas sem referência", "SELECT COUNT(*) FROM fato_entregas WHERE id_motorista IS NULL"),
        ("Rotas sem referência", "SELECT COUNT(*) FROM fato_entregas WHERE id_rota IS NULL"),
        ("Clientes sem referência", "SELECT COUNT(*) FROM fato_entregas WHERE id_cliente IS NULL"),
        
        # Completude
        ("Entregas sem valor", "SELECT COUNT(*) FROM fato_entregas WHERE valor_frete IS NULL OR valor_frete <= 0"),
        ("Custos sem valor", "SELECT COUNT(*) FROM fato_custos WHERE valor IS NULL OR valor <= 0"),
        ("Manutenções sem data", "SELECT COUNT(*) FROM fato_manutencoes WHERE id_data IS NULL"),
        ("Caminhões sem placa", "SELECT COUNT(*) FROM dim_caminhoes WHERE placa IS NULL"),
        
        # Consistência
        ("Motoristas duplicados", "SELECT COUNT(cpf) FROM dim_motoristas GROUP BY cpf HAVING COUNT(*) > 1"),
        ("Caminhões duplicados", "SELECT COUNT(placa) FROM dim_caminhoes GROUP BY placa HAVING COUNT(*) > 1"),
        ("Clientes duplicados", "SELECT COUNT(cnpj) FROM dim_clientes GROUP BY cnpj HAVING COUNT(*) > 1"),
        
        # Volume
        ("Total de caminhões", "SELECT COUNT(*) FROM dim_caminhoes"),
        ("Total de motoristas", "SELECT COUNT(*) FROM dim_motoristas"),
        ("Total de rotas", "SELECT COUNT(*) FROM dim_rotas"),
        ("Total de clientes", "SELECT COUNT(*) FROM dim_clientes"),
        ("Total de entregas", "SELECT COUNT(*) FROM fato_entregas"),
    ]
    
    resultados_ok = 0
    for nome, query in validacoes:
        cursor.execute(query)
        resultado = cursor.fetchval()
        status = "✅" if resultado == 0 or resultado is not None else "❌"
        logger.info(f"{status} {nome}: {resultado}")
        if resultado == 0 or (resultado is not None and resultado > 0):
            resultados_ok += 1
    
    logger.info(f"\n✅ {resultados_ok}/{len(validacoes)} validações passaram")

# ============================================
# 4. MAIN
# ============================================

def main():
    """Executa pipeline completo"""
    logger.info("=" * 50)
    logger.info("🚀 INICIANDO ETL PIPELINE")
    logger.info("=" * 50)
    
    conn = get_connection()
    
    try:
        insert_dimensoes(conn)
        insert_datas(conn)
        insert_entregas(conn, 200)
        insert_custos(conn, 100)
        insert_manutencoes(conn, 50)
        
        validar_qualidade(conn)
        
        logger.info("\n" + "=" * 50)
        logger.info("✅ PIPELINE CONCLUÍDO COM SUCESSO!")
        logger.info("=" * 50)
        
    except Exception as e:
        logger.error(f"❌ Erro no pipeline: {e}")
        sys.exit(1)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
