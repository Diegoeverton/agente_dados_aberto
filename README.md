# 🏛️ Simulador de Dados Abertos - Prefeitura

Sistema inteligente de análise de dados abertos municipais usando IA. Converse com os dados da prefeitura em linguagem natural e obtenha insights instantâneos sobre despesas, receitas e licitações.

## 🚀 Funcionalidades

- 🤖 **Agente de IA** - Interpreta perguntas em linguagem natural usando OpenAI
- 💾 **Banco de Dados Simulado** - Gera dados fictícios realistas com Faker
- 📊 **Visualizações Interativas** - Gráficos automáticos com Plotly
- 🔍 **Consultas SQL Inteligentes** - Converte perguntas em queries otimizadas
- 💬 **Interface Conversacional** - Chat intuitivo com Streamlit
- 📥 **Export de Dados** - Download de resultados em CSV

## 📦 Estrutura do Projeto

```
dados-abertos-ia/
├── app.py                      # Interface Streamlit
├── requirements.txt            # Dependências
├── .env                        # Variáveis de ambiente
├── src/
│   ├── agents/
│   │   ├── openai_agent.py    # Agente OpenAI
│   │   └── query_agent.py     # Executor de queries
│   ├── data/
│   │   ├── generator.py       # Gerador de dados (Faker)
│   │   └── database.py        # Gerenciador do banco
│   ├── models/
│   │   ├── despesa.py         # Modelo de Despesas
│   │   ├── receita.py         # Modelo de Receitas
│   │   └── licitacao.py       # Modelo de Licitações
│   ├── utils/
│   │   ├── prompts.py         # Templates de prompts
│   │   └── helpers.py         # Funções auxiliares
│   └── config/
│       └── settings.py        # Configurações
├── data_output/
│   └── prefeitura.db          # Banco SQLite (gerado)
└── tests/
    └── ...                    # Testes unitários
```

## 🛠️ Instalação

### Pré-requisitos

- Python 3.10 ou superior
- Conta OpenAI com API Key

### Passo a Passo

1. **Clone ou crie o projeto**
```bash
mkdir dados-abertos-ia
cd dados-abertos-ia
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente**

Crie um arquivo `.env` na raiz do projeto:
```env
OPENAI_API_KEY=sk-sua-chave-aqui
DATABASE_URL=sqlite:///data_output/prefeitura.db
NUM_DESPESAS=500
NUM_RECEITAS=300
NUM_LICITACOES=100
```

5. **Execute a aplicação**
```bash
streamlit run app.py
```

6. **Acesse no navegador**
```
http://localhost:8501
```

## 📊 Dados Gerados

O sistema gera automaticamente dados fictícios realistas de:

### Despesas
- Data da despesa
- Secretaria responsável
- Categoria (Material, Serviços, Obras, etc)
- Fornecedor e CNPJ
- Valor e status do pagamento
- Número do processo

### Receitas
- Data de arrecadação
- Fonte (Impostos, Taxas, Transferências, etc)
- Categoria e subcategoria
- Contribuinte (pessoa física ou jurídica)
- Valor e status

### Licitações
- Número e modalidade
- Datas de abertura/fechamento
- Objeto da licitação
- Empresas participantes
- Propostas e situação (vencedora, desclassificada)

## 💬 Exemplos de Perguntas

- "Quais foram as 10 maiores despesas este ano?"
- "Total de receitas por categoria"
- "Empresas que venceram licitações da Secretaria de Saúde"
- "Compare despesas e receitas por mês"
- "Gastos com medicamentos nos últimos 6 meses"
- "Licitações em aberto"
- "Fornecedores com mais contratos"

## 🔧 Tecnologias Utilizadas

- **OpenAI GPT-4o-mini** - Processamento de linguagem natural
- **Streamlit** - Interface web interativa
- **SQLAlchemy** - ORM para banco de dados
- **Faker** - Geração de dados fictícios
- **Pandas** - Manipulação de dados
- **Plotly** - Visualizações interativas
- **SQLite** - Banco de dados local

## 🔐 Segurança

- Apenas queries `SELECT` são permitidas
- Validação de SQL para prevenir injection
- API Key armazenada em variáveis de ambiente
- Dados fictícios (não contém informações reais)

## 🎯 Casos de Uso

- **Transparência Pública**: Simular portais de dados abertos
- **Treinamento**: Capacitar servidores em análise de dados
- **Demonstrações**: Apresentar soluções de BI com IA
- **Desenvolvimento**: Prototipar sistemas de análise governamental

## 📝 Personalização

### Adicionar Novas Secretarias
Edite `src/data/generator.py`:
```python
SECRETARIAS = [
    'Secretaria de Educação',
    'Secretaria de Segurança',  # Nova
    # ...
]
```

### Modificar Modelo de Dados
Adicione campos em `src/models/*.py`:
```python
class Despesa(Base):
    # ...
    novo_campo = Column(String(100))
```

### Customizar Prompts
Ajuste em `src/utils/prompts.py`:
```python
SYSTEM_PROMPT = """
Seu novo prompt aqui...
"""
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abrir um Pull Request

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 👨‍💻 Autor

Desenvolvido como demonstração de IA aplicada a dados governamentais.

## 📞 Suporte

Para dúvidas e sugestões, abra uma issue no repositório.

---

**⚠️ Aviso**: Este projeto gera dados fictícios para fins educacionais e de demonstração. Não utilize para produção sem adaptações adequadas.