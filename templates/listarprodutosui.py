import streamlit as st
from service import Service


class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Lista de Produtos")
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            for produto in produtos:
                if produto.imagem == "":
                    st.write(f"{produto.descricao} -- R$ {produto.preco:.2f} -- qtd: {produto.estoque}")
                else:
                    st.image(produto.imagem, caption=produto.descricao, width="content")
                    st.write(f"R$ {produto.preco:.2f} -- qtd: {produto.estoque}")
                st.divider()