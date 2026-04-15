-- 1. Receita total geral
SELECT
    SUM(total)                        AS receita_total,
    COUNT(*)                          AS total_pedidos,
    ROUND(AVG(total)::NUMERIC, 2)     AS ticket_medio
FROM vendas;

-- 2. Produtos mais vendidos (por quantidade)
SELECT
    produto,
    categoria,
    SUM(quantidade)                   AS unidades_vendidas,
    ROUND(SUM(total)::NUMERIC, 2)     AS receita_total
FROM vendas
GROUP BY produto, categoria
ORDER BY unidades_vendidas DESC
LIMIT 5;

-- 3. Receita por categoria
SELECT
    categoria,
    SUM(quantidade)                   AS unidades_vendidas,
    ROUND(SUM(total)::NUMERIC, 2)     AS receita_total,
    ROUND(
        SUM(total) * 100.0 / SUM(SUM(total)) OVER (), 2
    )                                 AS participacao_pct
FROM vendas
GROUP BY categoria
ORDER BY receita_total DESC;

-- 4. Receita por mês
SELECT
    TO_CHAR(data_pedido, 'YYYY-MM')   AS mes,
    COUNT(*)                          AS total_pedidos,
    ROUND(SUM(total)::NUMERIC, 2)     AS receita_total
FROM vendas
GROUP BY mes
ORDER BY mes;
