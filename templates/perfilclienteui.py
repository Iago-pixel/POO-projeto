import streamlit as st
from service import Service
import time


class PerfilClienteUI:
    @staticmethod
    def main():
        st.header("Meus Dados")
        op = Service.cliente_listar_id(st.session_state["usuario_id"])
        nome = st.text_input("Informe o novo nome", op.nome)
        email = st.text_input("Informe o novo e-mail", op.email)
        fone = st.text_input("Informe o novo telefone", op.fone)
        senha = st.text_input("Informe a nova senha", op.senha, type="password")
        tipo = st.selectbox("Tipo", ["cliente", "entregador"])
        if st.button("Atualizar"):
            id = op.id
            try:
                Service.cliente_atualizar(id, nome, email, fone, senha, tipo)
            except Exception as e:
                st.error(e)
                time.sleep(2)
                st.rerun()
            st.success("Cliente atualizado com sucesso")
