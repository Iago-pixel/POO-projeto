import streamlit as st
from service import Service
import time


class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir Conta no Sistema")
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o telefone")
        senha = st.text_input("Informe a senha", type="password")
        tipo = st.selectbox("Tipo", ["cliente", "entregador"])
        if st.button("Inserir"):
            try:
                Service.cliente_inserir(nome, email, fone, senha, tipo)
            except Exception as e:
                st.error(e)
                time.sleep(2)
                st.rerun()
            st.success("Conta criada com sucesso")
            time.sleep(2)
            st.rerun()
