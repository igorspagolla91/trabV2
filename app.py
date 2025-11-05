
import streamlit as st
import requests

st.set_page_config(page_title="Agente Corinthians IA", page_icon="⚽", layout="wide")

st.title("🤖 Agente de IA - Corinthians")
st.markdown("Este agente responde a perguntas sobre o **Sport Club Corinthians Paulista** utilizando uma base de dados e informações públicas.")

query = st.text_input("Faça uma pergunta sobre o Corinthians:")

if query:
    st.write("🔍 Buscando informações...")
    try:
        # Simulação de busca (você pode trocar por chamada à API real)
        response = requests.get(f"https://pt.wikipedia.org/api/rest_v1/page/summary/{'Corinthians'}")
        data = response.json()
        resumo = data.get("extract", "Não foi possível obter informações detalhadas agora.")
        st.subheader("📘 Resposta:")
        st.write(resumo)
    except Exception as e:
        st.error(f"Ocorreu um erro ao buscar dados: {e}")

st.sidebar.title("ℹ️ Sobre o agente")
st.sidebar.write("Este chatbot foi criado para fornecer informações sobre o Corinthians.")
st.sidebar.write("Base: Wikipedia e fontes esportivas públicas.")
