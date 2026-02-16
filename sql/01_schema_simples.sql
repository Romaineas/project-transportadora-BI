
--Schema Simples - Star Schema --
--============================================ 
-- 1. DIMENSÕES --
--============================================ 


CREATE TABLE dim_caminhoes (
    id_caminhao INT PRIMARY KEY IDENTITY(1,1),
    placa VARCHAR(20) NOT NULL,
    modelo VARCHAR(50),
    capacidade_kg DECIMAL(10,2),
    ano_fabricacao INT,
    data_criacao DATETIME DEFAULT GETDATE()
);


CREATE TABLE dim_data ( 
    id_data INT PRIMARY KEY IDENTITY(1,1),
    data DATE NOT NULL,
    ano INT,
    trimestre INT,
    mes INT,
    dia INT,
    dia_semana VARCHAR(20),
    data_criacao DATETIME DEFAULT GETDATE()
);



    CREATE TABLE dim_motoristas (
        id_motorista INT PRIMARY KEY IDENTITY(1,1),
        nome VARCHAR(100) NOT NULL,
        cpf VARCHAR(14) NOT NULL UNIQUE,
        data_nascimento DATE,
        data_contratacao DATE,
        data_criacao DATETIME DEFAULT GETDATE()
    );


CREATE TABLE dim_rotas (
    id_rota INT PRIMARY KEY IDENTITY(1,1),
    origem VARCHAR(100) NOT NULL,
    destino VARCHAR(100) NOT NULL,
    distancia_km DECIMAL(10,2),
    tempo_estimado_horas DECIMAL(5,2),
    data_criacao DATETIME DEFAULT GETDATE()
);


CREATE TABLE fato_custos (
    id_custo INT PRIMARY KEY IDENTITY(1,1),
    id_data INT NOT NULL,
    id_caminhao INT NOT NULL,
    id_motorista INT NOT NULL,
    valor DECIMAL(10,2),
    tipo_custo VARCHAR(50),
    descricao VARCHAR(200),
    data_criacao DATETIME DEFAULT GETDATE(),

    CONSTRAINT fk_custo_data FOREIGN KEY (id_data) REFERENCES dim_data(id_data),
    CONSTRAINT fk_custo_caminhao FOREIGN KEY (id_caminhao) REFERENCES dim_caminhoes(id_caminhao),
    CONSTRAINT fk_custo_motorista FOREIGN KEY (id_motorista) REFERENCES dim_motoristas(id_motorista)
);


CREATE TABLE fato_manutencoes (
    id_manutencao INT PRIMARY KEY IDENTITY(1,1),
    id_data INT NOT NULL,
    id_caminhao INT NOT NULL,
    tipo_manutencao VARCHAR(50),
    descricao VARCHAR(200),
    custo DECIMAL(10,2),
    data_criacao DATETIME DEFAULT GETDATE(),

    CONSTRAINT fk_manutencao_data FOREIGN KEY (id_data) REFERENCES dim_data(id_data),
    CONSTRAINT fk_manutencao_caminhao FOREIGN KEY (id_caminhao) REFERENCES dim_caminhoes(id_caminhao)
);


--============================================ 
--3. ÍNDICES PARA PERFORMANCE -- 
--============================================

CREATE INDEX idx_fato_entregas_data ON fato_entregas(id_data);
CREATE INDEX idx_fato_entregas_caminhao ON fato_entregas(id_camin
hao);
CREATE INDEX idx_fato_entregas_motorista ON fato_entregas(id_motorista);
CREATE INDEX idx_fato_custos_data ON fato_custos(id_data);
CREATE INDEX idx_fato_custos_caminhao ON fato_custos(id_caminhao);
CREATE INDEX idx_fato_custos_motorista ON fato_custos(id_motorista);
CREATE INDEX idx_fato_manutencoes_data ON fato_manutencoes(id_data);
CREATE INDEX idx_fato_manutencoes_caminhao ON fato_manutencoes(id_caminhao);



CREATE TABLE fato_entregas (
    id_entrega INT PRIMARY KEY IDENTITY(1,1),
    id_data INT NOT NULL,
    id_caminhao INT NOT NULL,
    id_motorista INT NOT NULL,
    id_rota INT NOT NULL,
    id_cliente INT NOT NULL,
    quantidade_volumes INT,
    peso_kg DECIMAL(10,2),
    valor_frete DECIMAL(10,2),
    status VARCHAR(20),
    tempo_real_horas DECIMAL(5,2),
    data_saida DATETIME,
    data_chegada DATETIME,
    observacoes VARCHAR(500),
    data_criacao DATETIME DEFAULT GETDATE(),

    CONSTRAINT fk_entrega_data FOREIGN KEY (id_data) REFERENCES dim_data(id_data),
    CONSTRAINT fk_entrega_caminhao FOREIGN KEY (id_caminhao) REFERENCES dim_caminhoes(id_caminhao),
    CONSTRAINT fk_entrega_motorista FOREIGN KEY (id_motorista) REFERENCES dim_motoristas(id_motorista),
    CONSTRAINT fk_entrega_rota FOREIGN KEY (id_rota) REFERENCES dim_rotas(id_rota),
    CONSTRAINT fk_entrega_cliente FOREIGN KEY (id_cliente) REFERENCES dim_clientes(id_cliente)
);


-- View para KPIs de entregas

CREATE VIEW vw_kpi_entregas AS 
SELECT 
    CAST(SUM(fe.valor_frete) AS DECIMAL(12,2)) as receita_total,
    COUNT(DISTINCT fe.id_entrega) as total_entregas,
    CAST(AVG(fe.valor_frete) AS DECIMAL(10,2)) as ticket_medio,
    CAST(SUM(fc.valor) AS DECIMAL(12,2)) as custo_total,
    CAST(SUM(fe.valor_frete) - SUM(fc.valor) AS DECIMAL(12,2)) as margem_bruta,
    CAST((SUM(fe.valor_frete) - SUM(fc.valor)) / NULLIF(SUM(fe.valor_frete), 0) * 100 AS DECIMAL(5,2)) as margem_percentual,
    COUNT(DISTINCT CASE WHEN fe.status = 'Entregue' THEN fe.id_entrega END) as entregas_sucesso,
    CAST(
        COUNT(DISTINCT CASE WHEN fe.status = 'Entregue' THEN fe.id_entrega END) * 100.0 
        / NULLIF(COUNT(DISTINCT fe.id_entrega), 0)
    AS DECIMAL(5,2)) as taxa_sucesso,
    SUM(fe.peso_kg) as peso_total_kg,
    CAST(AVG(fe.tempo_real_horas) AS DECIMAL(5,2)) as tempo_medio
FROM fato_entregas fe
LEFT JOIN fato_custos fc 
    ON fe.id_data = fc.id_data
   AND fe.id_caminhao = fc.id_caminhao
   AND fe.id_motorista = fc.id_motorista
WHERE fe.data_criacao >= DATEADD(MONTH, -12, GETDATE());


