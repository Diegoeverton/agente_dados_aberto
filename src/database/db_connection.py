import os 
from sqlalchemy import create_engine

DB_PATH = os.path.join("data", "dados_abertos.db")

def get_engine(echo: bool = False):
    """
        Retorna um objeto SQLAlchemy Engine conectado ao banco de dados SQLite.
    """
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    engine = create_engine(f"sqlite:///{DB_PATH}", echo=echo)
    return engine

def create_database():
    """
        Cria o banco de dados SQLite se ele não existir.
    """
    engine = get_engine()
    with engine.connect() as connection:
        pass  # A conexão cria o banco de dados se ele não existir
    print(f"[OK] Banco de dados criado em: {DB_PATH}")