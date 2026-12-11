import streamlit as st
from service import Service
import pandas as pd


class VisualizarEntregasUI:
    @staticmethod
    def main():
        st.header("Minhas Entregas")
        pedidos = [pedido.to_json() for pedido in Service.pedido_listar() if pedido.id_entregador == st.session_state["usuario_id"]]
        if len(pedidos) == 0: st.write("Nenhuma entrega cadastrada")
        else:
            df = pd.DataFrame(pedidos)
            st.dataframe(df)