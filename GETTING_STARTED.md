# 🚀 Guia Rápido - Como Começar

## Pré-requisitos

- **Power BI Desktop** (versão 2023.06+)
- **SQL Server Management Studio** ou **DBeaver**
- **SQL Server 2019** ou posterior
- **Git** (para clonar o repositório)
- **Python 3.8+** (opcional, para scripts de análise)

## ⚡ Setup em 5 Minutos

### 1️⃣ Clonar o Repositório
```bash
git clone https://github.com/seu-usuario/transportadora-bi-project.git
cd transportadora-bi-project
```

### 2️⃣ Configurar Banco de Dados

#### Opção A: SQL Server (Recomendado)
```bash
# Abra SQL Server Management Studio
# Execute na ordem:
1. scripts/01_criar_tabelas.sql
2. scripts/02_popular_dados.sql
```

#### Opção B: PostgreSQL
```bash
psql -U seu_usuario -d sua_database -f scripts/01_criar_tabelas.sql
psql -U seu_usuario -d sua_database -f scripts/02_popular_dados.sql
```

### 3️⃣ Conectar no Power BI

1. Abra **Power BI Desktop**
2. Clique em **Obter Dados** → **SQL Server**
3. Configure a conexão:
   ```
   Servidor: localhost (ou seu servidor)
   Banco de Dados: DB_Transportadora
   ```
4. Carregue as tabelas principais

### 4️⃣ Importar Medidas DAX

1. Abra a pasta `power-bi/`
2. Abra o arquivo do projeto PBIP em Power BI Desktop
3. Verifique as medidas em arquivos DAX

### 5️⃣ Executar Análises

```bash
# Scripts prontos em:
scripts/03_queries_analise.sql

# Copie e execute no SQL Server Management Studio
```

---

## 📊 Estrutura do Projeto

```
transportadora-bi-project/
│
├── 📄 README.md                    ← Documentação completa
├── 🤝 CONTRIBUTING.md              ← Como contribuir
├── 🚀 GETTING_STARTED.md           ← Este arquivo
├── .gitignore                      ← Configuração Git
├── .env.example                    ← Template de env vars
├── requirements.txt                ← Dependências Python
│
├── scripts/                        ← Scripts SQL
│   ├── 01_criar_tabelas.sql
│   ├── 02_popular_dados.sql
│   └── 03_queries_analise.sql
│
├── power-bi/                       ← Projetos Power BI (PBIP)
│
├── documentacao/                   ← Documentação técnica
│
└── imagens/                        ← Screenshots e diagramas
```

---

## 🔧 Configuração Avançada

### Variáveis de Ambiente

Crie um arquivo `.env` na raiz (não commitar para git):

```bash
# Copie o template
cp .env.example .env

# Edite com suas credenciais
DATA_SOURCE=localhost
INITIAL_CATALOG=DB_Transportadora
USER_ID=seu_usuario
PASSWORD=sua_senha
```

### Python para Análise Adicional

```bash
# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Instale dependências
pip install -r requirements.txt
```

---

## 📈 Próximos Passos

1. ✅ Banco de dados criado e populado
2. ✅ Power BI conectado aos dados
3. ⏭️ **Explore o dashboard**: Acesse os filtros e visuais
4. ⏭️ **Customize as medidas**: Ajuste conforme sua necessidade
5. ⏭️ **Crie novos relatórios**: Use como base para novos dashboards

---

## 🆘 Troubleshooting

### Erro: "Servidor não encontrado"
```
Solução: Verifique se o SQL Server está rodando
Services → SQL Server (MSSQLSERVER)
```

### Erro: "Banco de dados não existe"
```
Solução: Execute 01_criar_tabelas.sql antes de 02_popular_dados.sql
```

### Erro: "Sem permissão para conectar"
```
Solução: Ajuste conta de usuário em SQL Server Management Studio
Security → Logins → seu_usuario → Properties
```

### Power BI não consegue atualizar dados
```
Solução: 
1. Verifique credenciais em Power Query
2. Refresh → Edit Queries → SQL Server settings
3. Use "Windows authentication" ou credenciais do SQL Server
```

---

## 📚 Recursos Úteis

- [DAX Function Reference](https://dax.guide/)
- [SQL Server Documentation](https://docs.microsoft.com/sql)
- [Power BI Best Practices](https://powerbi.microsoft.com/en-us/documentation/)
- [Our Documentation](./documentacao/)

---

## 💡 Dicas

- **Backup:** Sempre faça backup do Power BI Desktop (`.pbix`) antes de alterações
- **Versionamento:** Use Git para rastrear mudanças nos scripts
- **Performance:** Teste medidas DAX com grandes volumes de dados
- **Documentação:** Comente suas medidas customizadas para referência futura

---

## 🚀 Pronto para Contribuir?

Visite [CONTRIBUTING.md](./CONTRIBUTING.md) para aprender como contribuir com o projeto!

---

**Dúvidas?** Abra uma [Issue](https://github.com/seu-usuario/transportadora-bi-project/issues) ou [Discussion](https://github.com/seu-usuario/transportadora-bi-project/discussions)
