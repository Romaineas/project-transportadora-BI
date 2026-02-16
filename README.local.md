# 🚚 Transportadora BI - Projeto Simples

> Sistema BI prático para análise de operações de logística

## 📊 Estrutura Rápida

```
transportadora-bi-project/
├── sql/
│   └── 01_schema_simples.sql     → Star schema (5 dim + 3 fatos)
├── etl/
│   └── pipeline.py               → Extract, Transform, Load
├── tests/
│   └── test_quality.py           → 20+ validações automáticas
├── .github/workflows/
│   └── etl-pipeline.yml          → CI/CD (GitHub Actions)
└── [arquivos de config]
```

## 🗄️ Banco de Dados (Star Schema)

### Dimensões (5)
- **dim_caminhoes** (8 veículos)
- **dim_motoristas** (8 motoristas)
- **dim_rotas** (8 rotas principais BR)
- **dim_clientes** (5 empresas)
- **dim_data** (5 anos de datas)

### Fatos (3)
- **fato_entregas** (200 simuladas)
- **fato_custos** (100 lançamentos)
- **fato_manutencoes** (histórico de manutenção)

## 🔄 Pipeline ETL

```
1. EXTRACT
   └─ Simula dados de múltiplas fontes
   
2. TRANSFORM
   ├─ Validação de formato
   ├─ Limpeza de duplicatas
   ├─ Tratamento de nulos
   └─ Cálculo de métricas
   
3. LOAD
   ├─ Upsert em dimensões
   ├─ Insert em fatos
   ├─ Cálculo de margens
   └─ Auditoria com timestamps
```

## 📊 KPIs Principais

| KPI | Descrição |
|-----|-----------|
| 💰 Receita Total | Faturamento gerado |
| 📈 Margem Bruta | Receita - Custos |
| % Margem | Margem / Receita * 100 |
| ✅ Taxa Sucesso | % entregas no prazo |
| 🎫 Ticket Médio | Valor médio / entrega |
| 🛣️ Custo por KM | Custo total / KM |
| 🚛 Utilização Frota | % veículos em operação |

## ✅ Validações de Qualidade (20+)

```
✔️ Integridade Referencial (4 testes)
   - FK caminhões, motoristas, rotas, clientes
   
✔️ Completude de Dados (4 testes)
   - Valores nulos, valores negativos
   - Campos obrigatórios
   
✔️ Consistência (4 testes)
   - CPF/CNPJ únicos
   - Datas válidas
   
✔️ Duplicatas (3 testes)
   - IDs duplicados
   - Registros duplicados
   
✔️ Volume (4 testes)
   - Caminhões: 8
   - Motoristas: 8
   - Rotas: 8
   - Clientes: 5
   
✔️ KPIs (3 testes)
   - Receita > 0
   - Custos > 0
   - Taxa sucesso > 50%
```

## 🚀 Quick Start

### 1. Criar Banco de Dados
```bash
sqlcmd -S localhost -i sql/01_schema_simples.sql
```

### 2. Rodar ETL
```bash
python etl/pipeline.py
```

### 3. Executar Testes de Qualidade
```bash
python tests/test_quality.py
```

### 4. Power BI
- Conectar ao SQL Server
- Importar tabelas e view `vw_kpi_entregas`
- Criar dashboards

## 🔗 Git Workflow

```
main (production)
  ↓
develop (integration)
  ↓
feature/* (desenvolvimento)
  ↓
staging (testes)
```

### Branches
- **main** - Produção (protegida)
- **develop** - Integração contínua
- **staging** - Testes antes de prod
- **feature/** - Features individuais

## 🎯 CI/CD Pipeline (GitHub Actions)

```
✅ Validate SQL       → Verifica sintaxe
✅ Test Python        → pytest, flake8, coverage
✅ Validate Data      → 20+ quality tests
✅ Deploy             → Push para staging/prod
✅ Notify             → Status do pipeline
```

## 📦 Dependências

```
Python 3.8+
├── pandas
├── pyodbc (SQL Server)
├── python-dotenv
├── pytest (testes)
└── flake8 (linting)
```

## 🔧 Configuração

1. Copie `.env.example` para `.env`
2. Configure variáveis:
   ```
   SQL_SERVER=localhost
   SQL_DATABASE=DB_Transportadora
   ```

## 📈 Próximas Melhorias

- [ ] Adicionar mais visualizações Power BI
- [ ] Implementar alertas automáticos
- [ ] Integrar APIs externas
- [ ] Machine Learning para otimização
- [ ] Dashboard mobile

## 📞 Contato

- GitHub: [@Romaineas](https://github.com/Romaineas)
- Email: romaine.santos@outlook.com

---

**⭐ Se útil, considere dar uma estrela!**
