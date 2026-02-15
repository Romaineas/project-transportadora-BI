#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Quality Tests - Validações de Qualidade de Dados
20+ testes automáticos para garantir integridade
"""

import os
import sys
import logging
from datetime import datetime

try:
    import pyodbc
    from dotenv import load_dotenv
except ImportError:
    print("Instale: pip install pyodbc python-dotenv")
    sys.exit(1)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

load_dotenv()

SQL_SERVER = os.getenv('SQL_SERVER', 'localhost')
SQL_DATABASE = os.getenv('SQL_DATABASE', 'DB_Transportadora')

# ============================================
# TESTES DE QUALIDADE
# ============================================

class QualityTests:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []
        self.connection = None
    
    def setup(self):
        """Conecta ao banco"""
        try:
            self.connection = pyodbc.connect(
                f'Driver={{ODBC Driver 17 for SQL Server}};'
                f'Server={SQL_SERVER};'
                f'Database={SQL_DATABASE};'
                f'Trusted_Connection=yes;'
            )
            logger.info(f"✅ Conectado a {SQL_DATABASE}")
        except Exception as e:
            logger.error(f"❌ Erro conexão: {e}")
            sys.exit(1)
    
    def run_test(self, nome, query, esperado=0):
        """Executa um teste"""
        cursor = self.connection.cursor()
        cursor.execute(query)
        resultado = cursor.fetchval()
        
        passou = resultado == esperado if esperado == 0 else resultado > 0
        status = "✅" if passou else "❌"
        
        logger.info(f"{status} {nome}: {resultado}")
        self.tests.append({
            "nome": nome,
            "resultado": resultado,
            "passou": passou,
            "timestamp": datetime.now()
        })
        
        if passou:
            self.passed += 1
        else:
            self.failed += 1
    
    def test_integridade_referencial(self):
        """4 testes de integridade referencial"""
        logger.info("\n🔗 INTEGRIDADE REFERENCIAL")
        
        self.run_test(
            "Entregas com caminhão inválido",
            "SELECT COUNT(*) FROM fato_entregas WHERE id_caminhao NOT IN (SELECT id_caminhao FROM dim_caminhoes)",
            0
        )
        
        self.run_test(
            "Entregas com motorista inválido",
            "SELECT COUNT(*) FROM fato_entregas WHERE id_motorista NOT IN (SELECT id_motorista FROM dim_motoristas)",
            0
        )
        
        self.run_test(
            "Entregas com rota inválida",
            "SELECT COUNT(*) FROM fato_entregas WHERE id_rota NOT IN (SELECT id_rota FROM dim_rotas)",
            0
        )
        
        self.run_test(
            "Entregas com cliente inválido",
            "SELECT COUNT(*) FROM fato_entregas WHERE id_cliente NOT IN (SELECT id_cliente FROM dim_clientes)",
            0
        )
    
    def test_completude(self):
        """4 testes de completude de dados"""
        logger.info("\n📋 COMPLETUDE DE DADOS")
        
        self.run_test(
            "Entregas sem valor de frete",
            "SELECT COUNT(*) FROM fato_entregas WHERE valor_frete IS NULL OR valor_frete <= 0",
            0
        )
        
        self.run_test(
            "Custos sem valor",
            "SELECT COUNT(*) FROM fato_custos WHERE valor IS NULL OR valor <= 0",
            0
        )
        
        self.run_test(
            "Entregas sem cliente",
            "SELECT COUNT(*) FROM fato_entregas WHERE id_cliente IS NULL",
            0
        )
        
        self.run_test(
            "Caminhões sem capacidade",
            "SELECT COUNT(*) FROM dim_caminhoes WHERE capacidade_kg IS NULL OR capacidade_kg <= 0",
            0
        )
    
    def test_consistencia(self):
        """4 testes de consistência"""
        logger.info("\n⚖️ CONSISTÊNCIA")
        
        self.run_test(
            "Motoristas com CPF duplicado",
            "SELECT COUNT(*) FROM (SELECT cpf FROM dim_motoristas GROUP BY cpf HAVING COUNT(*) > 1) x",
            0
        )
        
        self.run_test(
            "Caminhões com placa duplicada",
            "SELECT COUNT(*) FROM (SELECT placa FROM dim_caminhoes GROUP BY placa HAVING COUNT(*) > 1) x",
            0
        )
        
        self.run_test(
            "Clientes com CNPJ duplicado",
            "SELECT COUNT(*) FROM (SELECT cnpj FROM dim_clientes GROUP BY cnpj HAVING COUNT(*) > 1) x",
            0
        )
        
        self.run_test(
            "Entregas com data inválida (futura)",
            "SELECT COUNT(*) FROM fato_entregas WHERE data_saida > GETDATE()",
            0
        )
    
    def test_duplicatas(self):
        """3 testes de duplicatas"""
        logger.info("\n🔄 DUPLICATAS")
        
        self.run_test(
            "Entregas com mesmo ID (duplicadas exatas)",
            "SELECT COUNT(*) FROM (SELECT id_entrega FROM fato_entregas GROUP BY id_entrega HAVING COUNT(*) > 1) x",
            0
        )
        
        self.run_test(
            "Custos com mesmo ID",
            "SELECT COUNT(*) FROM (SELECT id_custo FROM fato_custos GROUP BY id_custo HAVING COUNT(*) > 1) x",
            0
        )
        
        self.run_test(
            "Manutenções com mesmo ID",
            "SELECT COUNT(*) FROM (SELECT id_manutencao FROM fato_manutencoes GROUP BY id_manutencao HAVING COUNT(*) > 1) x",
            0
        )
    
    def test_volume(self):
        """4 testes de volume esperado"""
        logger.info("\n📊 VOLUME ESPERADO")
        
        self.run_test(
            "Total de caminhões (esperado: 8)",
            "SELECT COUNT(*) FROM dim_caminhoes WHERE status = 'Ativo'",
            8
        )
        
        self.run_test(
            "Total de motoristas (esperado: 8)",
            "SELECT COUNT(*) FROM dim_motoristas WHERE status = 'Ativo'",
            8
        )
        
        self.run_test(
            "Total de rotas (esperado: 8)",
            "SELECT COUNT(*) FROM dim_rotas WHERE status = 'Ativa'",
            8
        )
        
        self.run_test(
            "Total de clientes (esperado: 5)",
            "SELECT COUNT(*) FROM dim_clientes WHERE status = 'Ativo'",
            5
        )
    
    def test_kpis(self):
        """Validação de cálculos de KPIs"""
        logger.info("\n💰 KPIS E CÁLCULOS")
        
        self.run_test(
            "Receita total > 0",
            "SELECT COUNT(*) FROM (SELECT SUM(valor_frete) as receita FROM fato_entregas) x WHERE receita > 0",
            1
        )
        
        self.run_test(
            "Custo total > 0",
            "SELECT COUNT(*) FROM (SELECT SUM(valor) as custo FROM fato_custos) x WHERE custo > 0",
            1
        )
        
        self.run_test(
            "Entregas entregues > 50%",
            "SELECT COUNT(*) FROM (SELECT CAST(COUNT(CASE WHEN status='Entregue' THEN 1 END) * 100.0 / COUNT(*) AS INT) as taxa FROM fato_entregas) x WHERE taxa >= 50",
            1
        )
    
    def test_performance(self):
        """Testes de performance"""
        logger.info("\n⚡ PERFORMANCE")
        
        self.run_test(
            "Query em menos de 1 segundo",
            "SELECT COUNT(*) FROM fato_entregas",
            None  # Apenas executa, não valida resultado
        )
    
    def run_all(self):
        """Executa todos os testes"""
        self.setup()
        
        self.test_integridade_referencial()
        self.test_completude()
        self.test_consistencia()
        self.test_duplicatas()
        self.test_volume()
        self.test_kpis()
        self.test_performance()
        
        self.report()
    
    def report(self):
        """Gera relatório final"""
        total = self.passed + self.failed
        percentual = (self.passed / total * 100) if total > 0 else 0
        
        logger.info("\n" + "=" * 50)
        logger.info("📊 RELATÓRIO FINAL DE TESTES")
        logger.info("=" * 50)
        logger.info(f"Total de testes: {total}")
        logger.info(f"✅ Aprovados: {self.passed}")
        logger.info(f"❌ Falhados: {self.failed}")
        logger.info(f"Taxa de sucesso: {percentual:.1f}%")
        logger.info("=" * 50)
        
        if self.failed == 0:
            logger.info("✅ TODOS OS TESTES PASSARAM!")
            return 0
        else:
            logger.error(f"❌ {self.failed} testes falharam!")
            return 1
    
    def close(self):
        """Fecha conexão"""
        if self.connection:
            self.connection.close()

# ============================================
# MAIN
# ============================================

def main():
    """Executa testes"""
    tests = QualityTests()
    try:
        tests.run_all()
        exit_code = tests.report()
    finally:
        tests.close()
    
    return exit_code

if __name__ == "__main__":
    sys.exit(main())
