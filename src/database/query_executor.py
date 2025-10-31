
""""
Esse arquivo é responsável por executar consultas SQL e retornar resultados como pandas.DataFrame,
para que possamos depois exibir facilmente na interface (Streamlit).


"""


# src/database/query_executor.py
from sqlalchemy import text
import pandas as pd
from .db_connection import get_engine

def executar_query(query: str) -> pd.DataFrame:
    """
    Executa uma query SQL no banco SQLite e retorna um DataFrame.
    """
    engine = get_engine()
    try:
        with engine.connect() as conn:
            result = conn.execute(text(query))
            df = pd.DataFrame(result.fetchall(), columns=result.keys())
        return df
    except Exception as e:
        print(f"[ERRO] Falha ao executar query: {e}")
        raise

def listar_tabelas() -> list[str]:
    """
    Retorna uma lista das tabelas existentes no banco SQLite.
    """
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
        tabelas = [r[0] for r in result.fetchall()]
    return tabelas

def visualizar_tabela(nome_tabela: str, limit: int = 5) -> pd.DataFrame:
    """
    Retorna as primeiras linhas de uma tabela.
    """
    query = f"SELECT * FROM {nome_tabela} LIMIT {limit}"
    return executar_query(query)
