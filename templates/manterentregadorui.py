import streamlit as st
import pandas as pd
import time
from service import Service


class ManterEntregadorUI:
    @staticmethod
    def main():
        st.header("Cadastro de Entregador")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterEntregadorUI.listar()
        with tab2: ManterEntregadorUI.inserir()
        with tab3: ManterEntregadorUI.atualizar()
        with tab4: ManterEntregadorUI.excluir()

    @staticmethod
    def listar():
        entregadores = [entregador for entregador in Service.cliente_listar() if entregador.tipo == "entregador"]
        if len(entregadores) == 0: st.write("Nenhum entregador cadastrado")
        else:
            list_dic = [obj.to_json() for obj in entregadores]
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    @staticmethod
    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o telefone")
        senha = st.text_input("Informe a senha", type="password")
        if st.button("Inserir"):
            try:
                Service.cliente_inserir(nome, email, fone, senha, "entregador")
            except Exception as e:
                st.error(e)
                time.sleep(2)
                st.rerun()
            st.success("Entregador inserido com sucesso")
            time.sleep(2)
            st.rerun()

    @staticmethod
    def atualizar():
        entregadores = [entregador for entregador in Service.cliente_listar() if entregador.tipo == "entregador"]
        if len(entregadores) == 0: st.write("Nenhum entregador cadastrado")
        else:
            op = st.selectbox("Atualização de Entregador", entregadores)
            nome = st.text_input("Novo nome", op.nome)
            email = st.text_input("Novo e-mail", op.email)
            fone = st.text_input("Novo fone", op.fone)
            senha = st.text_input("Informe a senha", op.senha, type="password")
            if st.button("Atualizar"):
                id = op.id
                try:
                    Service.cliente_atualizar(id, nome, email, fone, senha, "entregador")
                except Exception as e:
                    st.error(e)
                    time.sleep(2)
                    st.rerun()
                st.success("Entregador atualizado com sucesso")
                time.sleep(2)
                st.rerun()

    @staticmethod
    def excluir():
        entregadores = [entregador for entregador in Service.cliente_listar() if entregador.tipo == "entregador"]
        if len(entregadores) == 0: st.write("Nenhum entregador cadastrado")
        else:
            op = st.selectbox("Exclusão de Clientes", entregadores)
            if st.button("Excluir"):
                id = op.id
                try:
                    Service.cliente_excluir(id)
                except Exception as e:
                    st.error(e)
                    time.sleep(2)
                    st.rerun()
                st.success("Entregador excluído com sucesso")
                time.sleep(2)
                st.rerun()