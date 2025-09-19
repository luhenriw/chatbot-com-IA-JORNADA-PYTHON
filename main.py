# Chatbot com IA usando Streamlit + OpenAI API
# Para rodar o site

import streamlit as st
from openai import OpenAI

# Configuração do cliente OpenAI
modelo = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.write("### ChatBot com IA")

# session_state = memória do streamlit
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

# para adicionar uma mensagem
# session_state = ["lista_mensagens"].append(mensagem)

# exibir o histórico de msgs
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    texto = mensagem["content"]
    st.chat_message(role).write(texto)

# Entrada do usuário
mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    # user -> Humano
    # assistant -> IA
    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)

    # resposta da IA
    resposta_modelo = modelo.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-4o-mini"
    )
    print(resposta_modelo)
    resposta_ia = resposta_modelo.choices[0].message.content

    # exibir a resposta da IA na tela
    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)