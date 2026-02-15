-- ============================================
-- Schema Simples - Star Schema
-- ============================================
-- 5 Dimensões + 3 Fatos
-- Dados simulados: 8 caminhões, 8 motoristas, 8 rotas, 5 clientes
-- ============================================

-- ============================================
-- 1. DIMENSÕES
-- ============================================

CREATE TABLE dim_caminhoes (
    id_caminhao INT PRIMARY KEY,
    placa VARCHAR(10) UNIQUE,
    marca VARCHAR(30),
    modelo VARCHAR(30),
    ano_fabricacao INT,
    capacidade_kg DECIMAL(10,2),
    status VARCHAR(20),
    data_criacao DATETIME DEFAULT GETDATE()
);

CREATE TABLE dim_motoristas (
    id_motorista INT PRIMARY KEY,
    nome VARCHAR(100),
    cpf VARCHAR(14) UNIQUE,
    cnh VARCHAR(20),
    data_admissao DATE,
    status VARCHAR(20),
    data_criacao DATETIME DEFAULT GETDATE()
);

CREATE TABLE dim_rotas (
    id_rota INT PRIMARY KEY,
    origem VARCHAR(50),
    destino VARCHAR(50),
    distancia_km DECIMAL(10,2),
    tempo_horas DECIMAL(5,2),
    valor_base DECIMAL(10,2),
    status VARCHAR(20),
    data_criacao DATETIME DEFAULT GETDATE()
);

CREATE TABLE dim_clientes (
    id_cliente INT PRIMARY KEY,
    nome VARCHAR(100),
    cnpj VARCHAR(20) UNIQUE,
    segmento VARCHAR(50),
    status VARCHAR(20),
    data_criacao DATETIME DEFAULT GETDATE()
);

CREATE TABLE dim_data (
    id_data INT PRIMARY KEY,
    data_completa DATE UNIQUE,
    ano INT,
    mes INT,
    dia INT,
    nome_mes VARCHAR(15),
    eh_fim_semana BIT,
    eh_feriado BIT,
    data_criacao DATETIME DEFAULT GETDATE()
);

-- ============================================
-- 2. FATOS
-- ============================================

CREATE TABLE fato_entregas (
    id_entrega INT PRIMARY KEY IDENTITY(1,1),
    id_data INT,
    id_caminhao INT,
    id_motorista INT,
    id_rota INT,
    id_cliente INT,
    quantidade_volumes INT,
    peso_kg DECIMAL(10,2),
    valor_frete DECIMAL(10,2),
    status VARCHAR(20),
    tempo_real_horas DECIMAL(5,2),
    data_saida DATETIME,
    data_chegada DATETIME,
    observacoes VARCHAR(500),
    data_criacao DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (id_data) REFERENCES dim_data(id_data),
    FOREIGN KEY (id_caminhao) REFERENCES dim_caminhoes(id_caminhao),
    FOREIGN KEY (id_motorista) REFERENCES dim_motoristas(id_motorista),
    FOREIGN KEY (id_rota) REFERENCES dim_rotas(id_rota),
    FOREIGN KEY (id_cliente) REFERENCES dim_clientes(id_cliente)
);

CREATE TABLE fato_custos (
    id_custo INT PRIMARY KEY IDENTITY(1,1),
    id_data INT,
    id_caminhao INT,
    id_motorista INT,
    tipo_custo VARCHAR(50),
    valor DECIMAL(10,2),
    descricao VARCHAR(200),
    data_criacao DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (id_data) REFERENCES dim_data(id_data),
    FOREIGN KEY (id_caminhao) REFERENCES dim_caminhoes(id_caminhao),
    FOREIGN KEY (id_motorista) REFERENCES dim_motoristas(id_motorista)
);

CREATE TABLE fato_manutencoes (
    id_manutencao INT PRIMARY KEY IDENTITY(1,1),
    id_data INT,
    id_caminhao INT,
    tipo_manutencao VARCHAR(50),
    custo DECIMAL(10,2),
    dias_parado INT,
    descricao VARCHAR(200),
    data_criacao DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (id_data) REFERENCES dim_data(id_data),
    FOREIGN KEY (id_caminhao) REFERENCES dim_caminhoes(id_caminhao)
);

-- ============================================
-- 3. ÍNDICES PARA PERFORMANCE
-- ============================================

CREATE INDEX idx_fato_entregas_data ON fato_entregas(id_data);
CREATE INDEX idx_fato_entregas_caminhao ON fato_entregas(id_caminhao);
CREATE INDEX idx_fato_entregas_motorista ON fato_entregas(id_motorista);
CREATE INDEX idx_fato_entregas_rota ON fato_entregas(id_rota);
CREATE INDEX idx_fato_entregas_cliente ON fato_entregas(id_cliente);

CREATE INDEX idx_fato_custos_data ON fato_custos(id_data);
CREATE INDEX idx_fato_custos_tipo ON fato_custos(tipo_custo);

CREATE INDEX idx_fato_manutencoes_data ON fato_manutencoes(id_data);

-- ============================================
-- 4. VIEW DE ANÁLISE PRINCIPAL
-- ============================================

CREATE VIEW vw_kpi_entregas AS
SELECT 
    CAST(SUM(fe.valor_frete) AS DECIMAL(12,2)) as receita_total,
    COUNT(DISTINCT fe.id_entrega) as total_entregas,
    CAST(AVG(fe.valor_frete) AS DECIMAL(10,2)) as ticket_medio,
    CAST(SUM(fc.valor) AS DECIMAL(12,2)) as custo_total,
    CAST(SUM(fe.valor_frete) - SUM(fc.valor) AS DECIMAL(12,2)) as margem_bruta,
    CAST((SUM(fe.valor_frete) - SUM(fc.valor)) / NULLIF(SUM(fe.valor_frete), 0) * 100 AS DECIMAL(5,2)) as margem_percentual,
    COUNT(DISTINCT CASE WHEN fe.status = 'Entregue' THEN fe.id_entrega END) as entregas_sucesso,
    CAST(COUNT(DISTINCT CASE WHEN fe.status = 'Entregue' THEN fe.id_entrega END) * 100.0 / NULLIF(COUNT(DISTINCT fe.id_entrega), 0) AS DECIMAL(5,2)) as taxa_sucesso,
    SUM(fe.peso_kg) as peso_total_kg,
    CAST(AVG(fe.tempo_real_horas) AS DECIMAL(5,2)) as tempo_medio
FROM fato_entregas fe
LEFT JOIN fato_custos fc ON fe.id_entrega = fc.id_data
WHERE fe.data_criacao >= DATEADD(MONTH, -12, GETDATE());
GO

PRINT '✅ Schema criado com sucesso!';
