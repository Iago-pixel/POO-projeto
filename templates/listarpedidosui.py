import streamlit as st
import pandas as pd
from service import Service


class ListarPedidosUI:
    @staticmethod
    def main():
        st.header("Lista de Pedidos")
        vendas_id = [venda.id for venda in Service.venda_listar() if venda.id_cliente == st.session_state["usuario_id"]]
        pedidos = Service.pedido_listar()
        pedidos_cliente = []
        for pedido in pedidos:
            if pedido.id_venda in vendas_id:
                pedidos_cliente.append(pedido)
        if len(pedidos_cliente) == 0: st.write("Nenhuma pedido cadastrado")
        else:
            list_dic = [obj.to_json() for obj in pedidos_cliente]
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
