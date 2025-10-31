from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta
import os


fake = Faker("pt_BR")

def gerar_receitas(n=600, seed: int | None = 42, output_path='data/receitas.csv'):

    if seed is not None:
        Faker.seed(seed)
        random.seed(seed)   

    fontes = ["IPTU", "ISS", "Transferência Estadual", "Transferência Federal", "Multas", "Taxas", "Outras"]
    tipos = ["Tributo", "Transferência", "Contribuição", "Receita Patrimonial", "Serviços"]

    rows = []
    for i in range(n):
        data = fake.date_between(start_date='-2y', end_date='today')
        valor = round(random.uniform(500.0, 1000000.0), 2)
        fonte = random.choice(fontes)
        tipo = random.choice(tipos)
        descricao = f"Recebimento {fonte} - {fake.catch_phrase()}"
        documento = fake.bothify(text='DOC-########')

        rows.append({
            "id": fake.uuid4(),
            "data": data.isoformat(),
            "ano": data.year,
            "mes": data.month,
            "fonte_receita": fonte,
            "tipo_receita": tipo,
            "descricao": descricao,
            "valor": valor,
            "documento_referencia": documento
        })

        df = pd.DataFrame(rows)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"[OK] Gerado {len(df)} registros em {output_path}")
    return df


if __name__ == "__main__":
    gerar_receitas(n=600)