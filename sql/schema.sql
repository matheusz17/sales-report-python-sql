CREATE TABLE IF NOT EXISTS vendas (
    id             SERIAL PRIMARY KEY,
    data_pedido    DATE           NOT NULL,
    produto        VARCHAR(200)   NOT NULL,
    categoria      VARCHAR(100)   NOT NULL,
    quantidade     INTEGER        NOT NULL CHECK (quantidade > 0),
    preco_unitario NUMERIC(10, 2) NOT NULL CHECK (preco_unitario > 0),
    total          NUMERIC(10, 2) GENERATED ALWAYS AS (quantidade * preco_unitario) STORED
);
