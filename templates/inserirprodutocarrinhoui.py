import streamlit as st
from service import Service
import time


class InserirProdutoCarrinho:
    @staticmethod
    def main():
        st.header("Lista de Produtos")
        produtos = Service.produto_listar()
        usuario_id = st.session_state["usuario_id"]
        carrinho = Service.pegar_carrinho(usuario_id)
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            ids_produtos_no_carrinho = [
                venda_item.id_produto for venda_item in Service.venda_item_listar() if venda_item.id_venda == carrinho.id
            ]
            for produto in produtos:
                if produto.imagem == "":
                    st.write(f"{produto.descricao} -- R$ {produto.preco:.2f} -- qtd: {produto.estoque}")
                else:
                    st.image(produto.imagem, caption=produto.descricao, width="content")
                    st.write(f"R$ {produto.preco:.2f} -- qtd: {produto.estoque}")
                desable_button = produto.id in ids_produtos_no_carrinho or produto.estoque == 0
                if st.button("Inserir no carrinho", key=produto.id, disabled=desable_button):
                    try:
                        Service.venda_item_inserir(produto.preco, carrinho.id, produto.id)
                        Service.produto_atualizar(
                            produto.id,
                            produto.descricao,
                            produto.preco,
                            produto.estoque - 1,
                            produto.id_categoria,
                            produto.imagem
                        )
                    except Exception as e:
                        st.error(e)
                        time.sleep(2)
                        st.rerun()
                    Service.venda_atualizar_total(carrinho.id, usuario_id, carrinho.total + produto.preco)
                    st.success("Produto adicionado ao carrinho com sucesso")
                    time.sleep(2)
                    st.rerun()
                st.divider()
