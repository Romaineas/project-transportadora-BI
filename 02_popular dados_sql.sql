--1. POPULAR DIM_DATA

PRINT 'Populando dim_data...';

DELETE FROM dim_data;

DECLARE @data DATE = '2023-01-01';

WHILE @data <= '2026-12-31'
BEGIN
    INSERT INTO dim_data
    (
        id_data, data_completa, ano, mes, dia, nome_mes, eh_fim_semana
    )
    VALUES
    (
        CONVERT(INT, FORMAT(@data,'yyyyMMdd')),
        @data,
        YEAR(@data),
        MONTH(@data),
        DAY(@data),
        DATENAME(MONTH,@data),
        CASE WHEN DATEPART(WEEKDAY,@data) IN (1,7) THEN 1 ELSE 0 END
    );

    SET @data = DATEADD(DAY,1,@data);
END;

-- 5️⃣ Recriar as FKs

ALTER TABLE fato_custos
ADD CONSTRAINT fk_fato_custos_data
FOREIGN KEY (id_data) REFERENCES dim_data(id_data);

ALTER TABLE fato_manutencoes
ADD CONSTRAINT fk_fato_manutencoes_data
FOREIGN KEY (id_data) REFERENCES dim_data(id_data);

SELECT TOP 5 * FROM dim_data;


--2. CAMINHÕES

INSERT INTO dim_caminhoes (id_caminhao, placa, marca, modelo, ano_fabricacao, capacidade_kg, status)
VALUES
(1,'ABC-1234','Volvo','VM',2020,8000,'Ativo'),
(2,'DEF-5678','Scania','R440',2019,25000,'Ativo'),
(3,'GHI-9012','Volvo','FH',2021,8000,'Ativo'),
(4,'JKL-3456','Mercedes','Sprinter',2022,3000,'Ativo'),
(5,'MNO-7890','Scania','G420',2018,25000,'Ativo'),
(6,'PQR-2468','Volvo','VM',2020,8000,'Ativo'),
(7,'STU-1357','Iveco','Bitruck',2021,15000,'Ativo'),
(8,'VWX-9753','Mercedes','VUC',2023,3000,'Ativo');

--3. MOTORISTAS

INSERT INTO dim_motoristas (id_motorista, nome, cpf, cnh, data_admissao, status)
VALUES
(1,'João Silva','12345678900','E','2018-01-10','Ativo'),
(2,'Maria Santos','23456789011','D','2019-03-15','Ativo'),
(3,'Pedro Oliveira','34567890122','E','2017-06-20','Ativo'),
(4,'Ana Costa','45678901233','D','2020-09-05','Ativo'),
(5,'Carlos Souza','56789012344','E','2019-11-12','Ativo'),
(6,'Juliana Lima','67890123455','D','2021-02-18','Ativo'),
(7,'Roberto Alves','78901234566','E','2016-08-30','Ativo'),
(8,'Patricia Ferreira','89012345677','D','2022-05-10','Ativo');


--4. ROTAS

INSERT INTO dim_rotas (id_rota, origem, destino, distancia_km, tempo_horas, valor_base, status)
VALUES
(1,'São Paulo','Rio de Janeiro',430,6.5,2500,'Ativa'),
(2,'São Paulo','Belo Horizonte',586,8.5,3200,'Ativa'),
(3,'São Paulo','Curitiba',408,6,2200,'Ativa'),
(4,'Rio de Janeiro','Belo Horizonte',442,7,2400,'Ativa'),
(5,'São Paulo','Campinas',95,1.5,800,'Ativa'),
(6,'Curitiba','Florianópolis',300,4.5,1800,'Ativa'),
(7,'São Paulo','Ribeirão Preto',315,4,1900,'Ativa'),
(8,'Belo Horizonte','Brasília',716,10,3600,'Ativa');


--5. CLIENTES

INSERT INTO dim_clientes (id_cliente, nome, cnpj, segmento, status)
VALUES
(1,'Indústria ABC','12345678000190','Manufatura','Ativo'),
(2,'Comércio XYZ','23456789000101','Varejo','Ativo'),
(3,'Distribuidora 123','34567890000112','Distribuição','Ativo'),
(4,'Eletrônicos Tech','45678901000123','Tecnologia','Ativo'),
(5,'Alimentos Brasil','56789012000134','Alimentos','Ativo');

--6. FATO_ENTREGAS (50 entregas)

DECLARE @i INT = 1;

WHILE @i <= 50
BEGIN
    INSERT INTO fato_entregas
    (id_data, id_caminhao, id_motorista, id_rota, id_cliente, quantidade_volumes, peso_kg, valor_frete, status, tempo_real_horas, data_saida, data_chegada)
    VALUES
    (20250101 + @i, ((@i-1)%8)+1, ((@i-1)%8)+1, ((@i-1)%8)+1, ((@i-1)%5)+1,
     10 + @i,
     5000 + (@i*100),
     1500 + (@i*50),
     CASE WHEN @i%10=0 THEN 'Atrasada' ELSE 'Entregue' END,
     6 + (@i%5),
     DATEADD(DAY,@i,'2025-01-01'),
     DATEADD(DAY,@i,'2025-01-01 10:00'));
    SET @i+=1;
END;

-- 7. FATO_CUSTOS


INSERT INTO fato_custos (id_data,id_caminhao,id_motorista,tipo_custo,valor,descricao)
VALUES
(20250105,1,1,'Combustível',450,'Abastecimento'),
(20250110,1,1,'Manutenção',850,'Troca de óleo'),
(20250106,2,2,'Combustível',720,'Abastecimento'),
(20250107,3,3,'Pneu',1200,'Troca de pneus'),
(20250201,6,6,'Seguro',2500,'Seguro anual');

-- 8. FATO_MANUTENÇÕES

INSERT INTO fato_manutencoes (id_data,id_caminhao,tipo_manutencao,custo,dias_parado,descricao)
VALUES
(20250110,1,'Preventiva',850,1,'Revisão geral'),
(20250125,2,'Preventiva',1500,1,'Revisão 120k'),
(20250207,3,'Corretiva',1000,1,'Freios'),
(20250215,5,'Preventiva',2200,2,'Pneus'),
(20250220,7,'Corretiva',600,1,'Elétrica');



select * from dim_rotas;

