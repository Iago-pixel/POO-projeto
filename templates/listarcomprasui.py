import streamlit as st
import pandas as pd
from service import Service


class ListarComprasUI:
    @staticmethod
    def main():
        st.header("Lista de Compras")
        usuario_id = st.session_state["usuario_id"]
        compras = [compra for compra in Service.venda_listar() if compra.id_cliente == usuario_id and not compra.carrinho]
        if len(compras) == 0: st.write("Nenhuma compra cadastrada")
        else:
            list_dic = [obj.to_json() for obj in compras]
            df = pd.DataFrame(list_dic)
            st.dataframe(df)