"""
Gera o relatório de vendas consultando o PostgreSQL com SQL puro.
Exporta os resultados em CSV na pasta /outputs.
"""

import csv
import os
from database import get_connection

OUTPUTS_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")


def fetch(cursor, sql: str) -> list[dict]:
    cursor.execute(sql)
    columns = [desc[0] for desc in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def export_csv(filename: str, rows: list[dict]):
    os.makedirs(OUTPUTS_DIR, exist_ok=True)
    path = os.path.join(OUTPUTS_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Exportado: outputs/{filename}")


def print_table(title: str, rows: list[dict]):
    print(f"\n{'─' * 60}")
    print(f"  {title}")
    print(f"{'─' * 60}")
    if not rows:
        print("  Sem dados.")
        return
    headers = list(rows[0].keys())
    col_width = max(18, 60 // len(headers))
    print("  " + "  ".join(h.upper()[:col_width].ljust(col_width) for h in headers))
    print("  " + "  ".join("-" * col_width for _ in headers))
    for row in rows:
        print("  " + "  ".join(str(v)[:col_width].ljust(col_width) for v in row.values()))


def generate():
    conn = get_connection()
    cursor = conn.cursor()

    # ── 1. Resumo geral ───────────────────────────────────────────
    resumo = fetch(cursor, """
        SELECT
            COUNT(*)                          AS total_pedidos,
            SUM(quantidade)                   AS total_unidades,
            ROUND(SUM(total)::NUMERIC, 2)     AS receita_total,
            ROUND(AVG(total)::NUMERIC, 2)     AS ticket_medio
        FROM vendas;
    """)
    print_table("RESUMO GERAL", resumo)

    # ── 2. Top 5 produtos mais vendidos ──────────────────────────
    top_produtos = fetch(cursor, """
        SELECT
            produto,
            categoria,
            SUM(quantidade)               AS unidades_vendidas,
            ROUND(SUM(total)::NUMERIC, 2) AS receita_total
        FROM vendas
        GROUP BY produto, categoria
        ORDER BY unidades_vendidas DESC
        LIMIT 5;
    """)
    print_table("TOP 5 PRODUTOS MAIS VENDIDOS", top_produtos)
    export_csv("top_produtos.csv", top_produtos)

    # ── 3. Receita por categoria ──────────────────────────────────
    por_categoria = fetch(cursor, """
        SELECT
            categoria,
            SUM(quantidade)               AS unidades_vendidas,
            ROUND(SUM(total)::NUMERIC, 2) AS receita_total,
            ROUND(
                SUM(total) * 100.0 / SUM(SUM(total)) OVER (), 2
            )                             AS participacao_pct
        FROM vendas
        GROUP BY categoria
        ORDER BY receita_total DESC;
    """)
    print_table("RECEITA POR CATEGORIA", por_categoria)
    export_csv("receita_por_categoria.csv", por_categoria)

    # ── 4. Receita mensal ─────────────────────────────────────────
    por_mes = fetch(cursor, """
        SELECT
            TO_CHAR(data_pedido, 'YYYY-MM') AS mes,
            COUNT(*)                        AS total_pedidos,
            ROUND(SUM(total)::NUMERIC, 2)   AS receita_total
        FROM vendas
        GROUP BY mes
        ORDER BY mes;
    """)
    print_table("RECEITA POR MÊS", por_mes)
    export_csv("receita_por_mes.csv", por_mes)

    cursor.close()
    conn.close()
    print(f"\n{'─' * 60}")
    print("  Relatório concluído. Arquivos salvos em /outputs.")
    print(f"{'─' * 60}\n")


if __name__ == "__main__":
    generate()
