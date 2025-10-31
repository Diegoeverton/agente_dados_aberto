from src.data_generation.gerar_todos import gerar_todos_dados

if __name__ == "__main__":
    gerar_todos_dados()
    print("✅ Dados simulados criados! Execute `streamlit run src/ui/app_streamlit.py` para iniciar a interface.")
