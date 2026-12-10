# 🏋️ FitPulse Academia — Assistente Virtual com IA

Assistente virtual inteligente desenvolvido em Python para atendimento automatizado da **FitPulse Academia**, capaz de tirar dúvidas sobre planos e modalidades, além de realizar agendamentos de visitas, aulas experimentais e avaliações físicas utilizando **Function Calling** com a API do Google Gemini.

---

## ✨ Funcionalidades (v1.0 — MVP)

- **Atendimento Conversacional com Streaming:** Respostas em tempo real utilizando o modelo `gemini-3.1-flash-lite` via SDK oficial `google-genai`.
- **Agendamento Automatizado (Function Calling):** Coleta de dados do aluno (nome, telefone, objetivo, serviço desejado e data/horário) e registro automático em arquivo CSV.
- **Painel Administrativo Integrado:** Visualização em tempo real dos agendamentos registrados na barra lateral, com opção de exportação direta para `.csv`.
- **Configuração Flexível de Chave de API:** Suporte automático a `.streamlit/secrets.toml` para uso local e campo de entrada segura (`password`) na interface para visitantes.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.10+
- **IA Generativa:** Google Gemini API (`google-genai`)
- **Interface Web:** Streamlit
- **Manipulação de Dados:** Pandas

---

## 📂 Estrutura do Projeto

```text
fitpulse-chatbot/
├── .streamlit/
│   └── secrets.toml.example   # Modelo de configuração da chave de API
├── services/
│   ├── bot_service.py         # Configuração do Gemini, System Instructions e streaming
│   └── manage_data.py         # Tool de agendamento e persistência em CSV
├── app.py                     # Interface principal e gerenciamento de sessão Streamlit
├── logo.png                   # Identidade visual da FitPulse Academia
├── requirements.txt           # Dependências do projeto
└── README.md                  # Documentação do projeto

🚀 Como Executar Localmente
1. Clone o repositório
Bash

git clone [https://github.com/eide-tech/fitpulse-chatbot.git](https://github.com/eide-tech/fitpulse-chatbot.git)
cd fitpulse-chatbot

2. Crie e ative o ambiente virtual
Bash

python -m venv .venv

# No Linux/macOS:
source .venv/bin/activate

# No Windows:
.venv\Scripts\activate

3. Instale as dependências
Bash

pip install -r requirements.txt

4. Configure a Google API Key

Você pode configurar sua chave gratuita do Google AI Studio de duas formas:

    Opção A (Pela interface): Execute o aplicativo e insira a chave diretamente no campo "Sua Google API Key" na barra lateral.

    Opção B (Arquivo local): Copie o arquivo de exemplo e adicione sua chave:
    Bash

    cp .streamlit/secrets.toml.example .streamlit/secrets.toml

    Edite .streamlit/secrets.toml e preencha:
    Ini, TOML

    GOOGLE_API_KEY = "SUA_CHAVE_AQUI"

5. Inicie a aplicação
Bash

streamlit run app.py

🗺️ Roadmap de Evolução

    [x] v1.0.0 — MVP Funcional: Chatbot com streaming, Function Calling para agendamentos em CSV e painel administrativo em Streamlit.

    [ ] v2.0.0 — Front-end Customizado: Migração da interface para HTML5, CSS3 e JavaScript, desacoplando a API de atendimento do front-end.

    [ ] v2.1.0 — Persistência em Banco de Dados: Substituição do armazenamento em CSV por banco de dados relacional (SQLite/PostgreSQL).

