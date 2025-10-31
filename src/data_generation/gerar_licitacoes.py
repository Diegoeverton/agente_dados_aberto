# src/data_generation/gerar_licitacoes.py
from faker import Faker
import pandas as pd
import random
import os
from datetime import date

fake = Faker("pt_BR")

def gerar_licitacoes(n_licitacoes=200, n_empresas=150, seed: int | None = 42,
                     output_path_licitacoes="data/licitacoes.csv",
                     output_path_empresas="data/empresas.csv"):
    """
    Gera duas tabelas:
    - licitacoes: id_licitacao, numero, objeto, modalidade, data_abertura, valor_estimado, empresa_vencedora_id
    - empresas: id_empresa, nome, cnpj, telefone, endereco, ramo
    """
    if seed is not None:
        Faker.seed(seed + 2)
        random.seed(seed + 2)

    modalidades = ["Concorrência", "Tomada de Preços", "Convite", "Pregão Presencial", "Pregão Eletrônico", "Inexigibilidade"]
    ramos = ["Construção", "Serviços Gerais", "Tecnologia", "Saúde", "Transporte", "Fornecimento de Alimentos", "Consultoria"]

    empresas = []
    for i in range(n_empresas):
        empresas.append({
            "id_empresa": f"EMP{str(i+1).zfill(4)}",
            "nome": fake.company(),
            "cnpj": fake.cnpj(),
            "telefone": fake.phone_number(),
            "endereco": fake.address().replace("\n", ", "),
            "ramo": random.choice(ramos)
        })
    df_emp = pd.DataFrame(empresas)

    licitacoes = []
    for i in range(n_licitacoes):
        data_abertura = fake.date_between(start_date='-2y', end_date='today')
        valor_estimado = round(random.uniform(5000.0, 10_000_000.0), 2)
        modalidade = random.choice(modalidades)
        objeto = fake.sentence(nb_words=random.randint(4, 12))
        numero = f"LCT-{fake.unique.numerify(text='######')}"
        empresa_vencedora = random.choice(empresas)["id_empresa"]

        licitacoes.append({
            "id_licitacao": fake.uuid4(),
            "numero": numero,
            "objeto": objeto,
            "modalidade": modalidade,
            "data_abertura": data_abertura.isoformat(),
            "valor_estimado": valor_estimado,
            "empresa_vencedora_id": empresa_vencedora
        })

    df_lic = pd.DataFrame(licitacoes)

    os.makedirs(os.path.dirname(output_path_licitacoes), exist_ok=True)
    df_lic.to_csv(output_path_licitacoes, index=False)
    df_emp.to_csv(output_path_empresas, index=False)

    print(f"[OK] Gerado {len(df_lic)} licitações em {output_path_licitacoes}")
    print(f"[OK] Gerado {len(df_emp)} empresas em {output_path_empresas}")
    return df_lic, df_emp

if __name__ == "__main__":
    gerar_licitacoes()
