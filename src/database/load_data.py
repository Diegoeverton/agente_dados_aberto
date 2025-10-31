
"""
Esse módulo carrega os CSVs (gerados pela etapa anterior) no banco SQLite.
Cada arquivo vira uma tabela com o mesmo nome (ex: despesas, receitas, licitacoes, empresas).

"""


# src/database/load_data.py
import os
import pandas as pd
from sqlalchemy import text
from .db_connection import get_engine

def carregar_csv_para_db(engine, tabela, caminho_csv):
    """
    Carrega um CSV para o banco de dados como uma tabela.
    Substitui a tabela se ela já existir.
    """
    if not os.path.exists(caminho_csv):
        print(f"[ERRO] Arquivo {caminho_csv} não encontrado.")
        return

    df = pd.read_csv(caminho_csv)
    df.to_sql(tabela, con=engine, if_exists="replace", index=False)
    print(f"[OK] Tabela '{tabela}' criada com {len(df)} registros.")

def carregar_todos():
    """
    Carrega todas as tabelas (despesas, receitas, licitacoes, empresas)
    a partir dos arquivos CSV gerados pelo Faker.
    """
    engine = get_engine()

    arquivos = {
        "despesas": "data/despesas.csv",
        "receitas": "data/receitas.csv",
        "licitacoes": "data/licitacoes.csv",
        "empresas": "data/empresas.csv"
    }

    for tabela, caminho in arquivos.items():
        carregar_csv_para_db(engine, tabela, caminho)

    # teste de leitura
    with engine.connect() as conn:
        qtd = conn.execute(text("SELECT COUNT(*) FROM despesas")).scalar()
        print(f"[INFO] Banco carregado. Tabela despesas contém {qtd} linhas.")
