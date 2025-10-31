import streamlit as st
from src.ai_agent.query_generator import gerar_query
from src.database.db_connection import get_engine
import pandas as pd

st.title("💬 Simulador de Dados Abertos Municipais")
st.write("Faça perguntas sobre despesas, receitas e licitações da prefeitura.")

user_input = st.text_input("Digite sua pergunta:")

if user_input:
    query = gerar_query(user_input)
    st.code(query, language="sql")
    try:
        engine = get_engine()
        df = pd.read_sql_query(query, engine)
        st.dataframe(df)
    except Exception as e:
        st.error(f"Erro ao executar consulta: {e}")
