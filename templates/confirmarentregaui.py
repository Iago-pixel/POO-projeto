import streamlit as st
from service import Service
import time


class ConfirmarEntregaUI:
    @staticmethod
    def main():
        st.header("Confirmar Entrega")
        usuario_id = st.session_state["usuario_id"]
        pedidos = [pedido for pedido in Service.pedido_listar() if pedido.id_entregador == usuario_id and pedido.status == "enviado"]
        if len(pedidos) == 0: st.write("Não há pedidos para entregar")
        else:
            for pedido in pedidos:
                st.write(f"id {pedido.id} -- id da venda {pedido.id_venda}")
                if st.button("Entregar", key=pedido.id):
                    Service.entregar_pedido(pedido.id)
                    st.success("Status do pedido foi atualizado")
                    time.sleep(2)
                    st.rerun()
                st.divider()