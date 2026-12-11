import streamlit as st
from service import Service
import pandas as pd
import time


class DistribuirEntregaUI:
    @staticmethod
    def main():
        st.header("Distribuir Entregas")
        pedidos = [pedido for pedido in Service.pedido_listar() if pedido.status == "pedido realizado"]
        entregadores = [entregador for entregador in Service.cliente_listar() if entregador.tipo == "entregador"]
        tem_pedidos = len(pedidos) != 0
        if len(entregadores) == 0: st.write("Não há entregadores cadastrados")
        if not tem_pedidos: st.write("Não há pedidos pendentes")
        for entregador in entregadores:
            st.title(f"{entregador.id} -- {entregador.nome}")
            st.write(f"{entregador.email} -- tel. {entregador.fone}")
            pedido = st.selectbox("Pedidos", pedidos, key=f"seletor-{entregador.id}", disabled=not tem_pedidos)
            if st.button("Adicionar entrega", key=f"botao-{entregador.id}", disabled=not tem_pedidos):
                Service.enviar_pedido(pedido.id, entregador.id)
                st.success("Entrega adicionada ao entregador com sucesso")
                time.sleep(2)
                st.rerun()
        lista_pedidos_entregador = [pedido for pedido in Service.pedido_listar() if pedido.id_entregador == entregador.id]
        if len(lista_pedidos_entregador) == 0: st.write("Nenhuma entrega cadastrada para este entregador")
        else:
            list_dic = [obj.to_json() for obj in lista_pedidos_entregador]
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
        st.divider()