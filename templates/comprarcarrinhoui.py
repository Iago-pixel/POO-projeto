import streamlit as st
from service import Service
import time


class ComprarCarrinhoUI:
    @staticmethod
    def main():
        st.header("Comprar Carrinho")
        usuario_id = st.session_state["usuario_id"]
        carrinho = Service.pegar_carrinho(usuario_id)
        itens = [item for item in Service.venda_item_listar() if item.id_venda == carrinho.id]
        if len(itens) == 0: st.write("Carrinho vazio")
        else:
            for item in itens:
                produto = Service.produto_listar_id(item.id_produto)
                st.write(f"{produto.descricao} -- qtd: {item.qtd} -- R$ {(item.qtd*item.preco):.2f}")
            st.write(f"Total: R$ {carrinho.total:.2f}")
            if st.button("Comprar"):
                Service.vender_carrinho(carrinho.id, carrinho.id_cliente, carrinho.total)
                Service.criar_pedido(carrinho.id)
                st.success("Carrinho comprado com sucesso")
                time.sleep(2)
                st.rerun()