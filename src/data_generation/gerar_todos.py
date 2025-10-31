from gerar_despesas import gerar_despesas
from gerar_licitacoes import gerar_licitacoes
from gerar_receitas import gerar_receitas   


def gerar_todos(n_despesas=1000, n_receitas=600, n_licitacoes = 200, n_empresas=150, seed=42):
    gerar_despesas(n=n_despesas, seed=seed, output_path="data/despesas.csv")
    gerar_receitas(n=n_receitas, seed=seed, output_path="data/receitas.csv")
    gerar_licitacoes(n_licitacoes=n_licitacoes, n_empresas=n_empresas, seed=seed,
                     output_path_empresas="data/empresas.csv",
                     output_path_licitacoes="data/licitacoes.csv")
    
if __name__ == "__main__":
    gerar_todos()
