import streamlit as st
import pandas as pd
from service import Service


class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Lista de Produtos")
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            list_dic = [obj.to_json() for obj in produtos]
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
