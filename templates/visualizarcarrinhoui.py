import streamlit as st
from service import Service
import time


class VisualizarCarrinhoUI:
    @staticmethod
    def main():
        st.header("Visualizar Carrinho")
        usuario_id = st.session_state["usuario_id"]
        carrinho = Service.pegar_carrinho(usuario_id)
        itens_carrinho = [item_vendido for item_vendido in Service.venda_item_listar() if item_vendido.id_venda == carrinho.id]
        if len(itens_carrinho) == 0: st.write("Nenhum produto comprado")
        else:
            for item in itens_carrinho:
                produto = Service.produto_listar_id(item.id_produto)
                if produto.imagem == "":
                    st.write(f"{produto.descricao} -- R$ {produto.preco:.2f} -- qtd: {item.qtd}")
                else:
                    st.image(produto.imagem, caption=produto.descricao, width="content")
                    st.write(f"R$ {produto.preco:.2f} -- qtd: {item.qtd}")
                if st.button("Adicionar unidade", key=f"add-{item.id}"):
                    if produto.estoque > 0:
                        try:
                            Service.venda_item_atualizar(item.id, item.qtd + 1, item.preco, item.id_venda, item.id_produto)
                            Service.produto_atualizar(produto.id, produto.descricao, produto.preco, produto.estoque - 1, produto.id_categoria)
                        except Exception as e:
                            st.error(e)
                            time.sleep(2)
                            st.rerun()
                        Service.venda_atualizar_total(carrinho.id, usuario_id, carrinho.total + item.preco)
                        st.success("Quantidade atualizada")
                        time.sleep(2)
                        st.rerun()
                    else:
                        st.error("Estoque insuficiente")
                        time.sleep(2)
                        st.rerun()
                if st.button("Remover unidade", key=f"remove-{item.id}"):
                    Service.venda_atualizar_total(carrinho.id, usuario_id, carrinho.total - item.preco)
                    Service.produto_atualizar(produto.id, produto.descricao, produto.preco, produto.estoque + 1, produto.id_categoria)
                    if item.qtd == 1:
                        Service.venda_item_excluir(item.id)
                        st.success("Produto excluído do carrinho")
                        time.sleep(2)
                        st.rerun()
                    else:
                        Service.venda_item_atualizar(item.id, item.qtd - 1, item.preco, item.id_venda, item.id_produto)
                        st.success("Quantidade atualizada")
                        time.sleep(2)
                        st.rerun()
                st.divider()
            st.write(f"Total: R$ {carrinho.total:.2f}")