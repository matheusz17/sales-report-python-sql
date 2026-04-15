"""
Lê o CSV de vendas e carrega no PostgreSQL.
"""

import csv
import os
from database import get_connection

CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "vendas.csv")


def load_csv():
    conn = get_connection()
    cursor = conn.cursor()

    # Limpa dados anteriores para evitar duplicatas
    cursor.execute("DELETE FROM vendas;")

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [
            (
                row["data_pedido"],
                row["produto"],
                row["categoria"],
                int(row["quantidade"]),
                float(row["preco_unitario"].replace(",", ".")),
            )
            for row in reader
        ]

    cursor.executemany(
        "INSERT INTO vendas (data_pedido, produto, categoria, quantidade, preco_unitario) VALUES (%s, %s, %s, %s, %s);",
        rows,
    )

    conn.commit()
    print(f"{len(rows)} registros carregados.")
    cursor.close()
    conn.close()


if __name__ == "__main__":
    load_csv()
