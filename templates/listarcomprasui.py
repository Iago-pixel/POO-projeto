import streamlit as st
from service import Service


class ListarComprasUI:
    @staticmethod
    def main():
        st.header("Lista de Compras")
        usuario_id = st.session_state["usuario_id"]
        compras = [compra for compra in Service.venda_listar() if compra.id_cliente == usuario_id and not compra.carrinho]
        if len(compras) == 0: st.write("Nenhuma compra cadastrada")
        else:
            for compra in compras:
                st.title(f"Compra id {compra.id}")
                itens = [item for item in Service.venda_item_listar() if item.id_venda == compra.id]
                for item in itens:
                    produto = Service.produto_listar_id(item.id_produto)
                    if produto.imagem == "":
                        st.write(f"{produto.descricao} -- R$ {produto.preco:.2f} -- qtd: {item.qtd}")
                    else:
                        st.image(produto.imagem, caption=produto.descricao, width="content")
                        st.write(f"R$ {produto.preco:.2f} -- qtd: {item.qtd}")
                st.write(f"Total: R$ {compra.total:.2f}")
                st.divider()