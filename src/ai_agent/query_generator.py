from .openai_client import client

def gerar_query(prompt_user):
    system_prompt = (
        "Você é um assistente que gera consultas SQL para um banco de dados SQLite "
        "com tabelas: despesas, receitas e licitacoes. "
        "Responda apenas com a consulta SQL."
    )
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt_user}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip()
