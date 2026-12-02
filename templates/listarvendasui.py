import streamlit as st
import pandas as pd
from service import Service


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Lista de Vendas")
        vendas = Service.venda_listar()
        if len(vendas) == 0: st.write("Nenhuma venda cadastrada")
        else:
            list_dic = [obj.to_json() for obj in vendas]
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
