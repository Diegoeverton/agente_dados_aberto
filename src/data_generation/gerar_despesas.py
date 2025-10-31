# src/data_generation/gerar_despesas.py
from faker import Faker
import pandas as pd
import random
import os
from datetime import datetime, timedelta

fake = Faker("pt_BR")

def gerar_despesas(n=1000, seed: int | None = 42, output_path="data/despesas.csv"):
    """
    Gera um CSV com despesas municipais simuladas.
    Colunas sugeridas: id, data, ano, mes, secretaria, funcional_programa, descricao, fornecedor, cnpj_fornecedor, numero_empenho, valor, modalidade_pagamento
    """
    if seed is not None:
        Faker.seed(seed)
        random.seed(seed)

    secretarias = ["Educação", "Saúde", "Infraestrutura", "Administração", "Segurança", "Cultura", "Meio Ambiente", "Transporte"]
    modalidades = ["Transferência", "Compra", "Serviço", "Contrato", "Pagamento Eletrônico", "Diária"]

    rows = []
    hoje = datetime.today()
    for i in range(n):
        data = fake.date_between(start_date='-2y', end_date='today')
        valor = round(random.uniform(200.0, 500000.0), 2)
        fornecedor = fake.company()
        cnpj = fake.cnpj()
        secretaria = random.choice(secretarias)
        descricao = fake.sentence(nb_words=random.randint(4, 12))
        numero_empenho = f"EM{fake.unique.numerify(text='######')}"
        modalidade = random.choice(modalidades)
        ano = data.year
        mes = data.month

        rows.append({
            "id": fake.uuid4(),
            "data": data.isoformat(),
            "ano": ano,
            "mes": mes,
            "secretaria": secretaria,
            "funcional_programa": f"{random.randint(100,999)} - {secretaria}",
            "descricao": descricao,
            "fornecedor": fornecedor,
            "cnpj_fornecedor": cnpj,
            "numero_empenho": numero_empenho,
            "valor": valor,
            "modalidade_pagamento": modalidade
        })

    df = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"[OK] Gerado {len(df)} registros em {output_path}")
    return df

if __name__ == "__main__":
    gerar_despesas(n=1000)
    print("✅ Dados simulados criados! Execute `streamlit run src/ui/app_streamlit.py` para iniciar a interface.")
    