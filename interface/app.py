import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

engine = create_engine(f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")

st.set_page_config(page_title="Industrial Copilot", page_icon="🏭", layout="wide")

st.title("🏭 Industrial Copilot")
st.caption("Agent IA pour l'analyse de données industrielles")

# Switch BDD / Web / Auto
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🗄️ Mode BDD", use_container_width=True):
        st.session_state.mode = "BDD"
with col2:
    if st.button("🌐 Mode Web", use_container_width=True):
        st.session_state.mode = "Web"
with col3:
    if st.button("🤖 Mode Auto", use_container_width=True):
        st.session_state.mode = "Auto"

if "mode" not in st.session_state:
    st.session_state.mode = "Auto"

st.info(f"Mode actuel : {st.session_state.mode}")

# Historique de conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input utilisateur
if prompt := st.chat_input("Posez votre question sur les données industrielles..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = f"Mode {st.session_state.mode} — Question reçue : '{prompt}'. L'agent IA sera connecté prochainement !"
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})