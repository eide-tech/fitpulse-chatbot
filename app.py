import os
import pandas as pd
import streamlit as st
from google.genai.errors import ServerError, APIError
from services.bot_service import iniciar_novo_chat, enviar_mensagem_stream
from services.manage_data import NOME_ARQUIVO

st.set_page_config(page_title="FitPulse - Atendimento Academia", page_icon="🏋️", layout="wide")


st.title("🏋️ FitPulse - Atendimento da Academia")
st.caption("Assistente Virtual para Matrículas, Planos, Avaliações Físicas e Aulas Experimentais")

# --- Painel de Controle na Barra Lateral ---
with st.sidebar:
    st.image("logo.png", width=220)
    # Tenta pegar a chave do secrets local; se não houver, pede ao usuário na tela
    try:
        api_key = st.secrets.get("GOOGLE_API_KEY", "")
    except Exception:
        api_key = ""
    if not api_key:
        api_key = st.text_input(
            "Sua Google API Key",
            type="password",
            help="Obtenha sua chave gratuita no Google AI Studio"
        )

    st.header("📊 Painel de Agendamentos")
    if os.path.exists(NOME_ARQUIVO):
        df_agendamentos = pd.read_csv(NOME_ARQUIVO)
        st.dataframe(df_agendamentos, use_container_width=True)
        
        # Botão para baixar o arquivo CSV diretamente na tela
        with open(NOME_ARQUIVO, "rb") as file:
            st.download_button(
                label="📥 Baixar CSV de Agendamentos",
                data=file,
                file_name="agendamentos_academia.csv",
                mime="text/csv",
            )
    else:
        st.info("Nenhum agendamento registrado até o momento.")

if not api_key:
    st.info("👈 Insira sua **Google API Key** na barra lateral para iniciar o atendimento.")
    st.stop()

if "chat_session" not in st.session_state or st.session_state.get("api_key_atual") != api_key:
    st.session_state.chat_session = iniciar_novo_chat(api_key)
    st.session_state.api_key_atual = api_key

   

# --- Lógica do Chatbot ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant", 
            "content": "Olá! Bem-vindo à FitPulse Academia! 💪 Como posso ajudar você hoje com planos, horários, aulas experimentais ou avaliação física?"
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Digite sua dúvida ou solicite um agendamento..."):
    with st.chat_message("user"):
        st.write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        try:
            resposta_stream = enviar_mensagem_stream(st.session_state.chat_session, prompt)
            resposta_completa = st.write_stream(chunk.text for chunk in resposta_stream if chunk.text)
            
            st.session_state.messages.append({"role": "assistant", "content": resposta_completa})
            
            # Recarrega a página para atualizar a barra lateral caso um agendamento tenha sido salvo
            st.rerun()

        except ServerError as e:
            st.error(e)
        except APIError as e:
            st.error(f"⚠️ Erro de API: {e.message}")
        except Exception as e:
            st.error(f"⚠️ Erro inesperado: {str(e)}")
