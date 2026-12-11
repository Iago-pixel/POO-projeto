import streamlit as st
import pandas as pd
from service import Service


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Lista de Vendas")
        pedidos = Service.pedido_listar()
        if len(pedidos) == 0: st.write("Nenhuma venda cadastrada")
        else:
            list_dic = []
            for pedido in pedidos:
                venda = Service.venda_listar_id(pedido.id_venda)
                list_dic.append({**venda.to_json(), "pedido": pedido.status})
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
