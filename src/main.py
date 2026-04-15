"""
Relatório de Vendas — E-commerce
Ponto de entrada do projeto.

Uso:
    python src/main.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from database import setup_database
from load_data import load_csv
from report import generate


def main():
    print("\n=== Relatório de Vendas — E-commerce ===\n")

    print("[1/3] Configurando banco de dados...")
    setup_database()

    print("[2/3] Carregando dados do CSV...")
    load_csv()

    print("[3/3] Gerando relatório...\n")
    generate()


if __name__ == "__main__":
    main()
