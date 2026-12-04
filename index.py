from templates.manterclienteui import ManterClienteUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.listarvendasui import ListarVendasUI
from templates.listarprodutosui import ListarProdutosUI
from templates.inserirprodutocarrinhoui import InserirProdutoCarrinho
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI
from templates.comprarcarrinhoui import ComprarCarrinhoUI
from templates.listarcomprasui import ListarComprasUI
from service import Service
import streamlit as st


class IndexUI:
    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox("Menu", [
            "Cadastro de Clientes",
            "Cadastro de Categorias",
            "Cadastro de Produtos",
            "Reajustar Preços",
            "Listar as Vendas"
        ])
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Cadastro de Categorias": ManterCategoriaUI.main()
        if op == "Cadastro de Produtos": ManterProdutoUI.main()
        if op == "Reajustar Preços": ReajustarProdutoUI.main()
        if op == "Listar as Vendas": ListarVendasUI.main()

    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox("Menu", [
            "Meus Dados",
            "Listar Produtos",
            "Inserir Produto no Carrinho",
            "Visualizar Carrinho",
            "Comprar o Carrinho",
            "Listar Minhas Compras"
        ])
        if op == "Meus Dados": PerfilClienteUI.main()
        if op == "Listar Produtos": ListarProdutosUI.main()
        if op == "Inserir Produto no Carrinho": InserirProdutoCarrinho.main()
        if op == "Visualizar Carrinho": VisualizarCarrinhoUI.main()
        if op == "Comprar o Carrinho": ComprarCarrinhoUI.main()
        if op == "Listar Minhas Compras": ListarComprasUI.main()

    @classmethod
    def sidebar(cls):
        if "usuario_id" not in st.session_state:
            cls.menu_visitante()
        else:
            admin = st.session_state["usuario_nome"] == "admin"
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if admin: cls.menu_admin()
            else: cls.menu_cliente()
            cls.sair_do_sistema()

    @classmethod
    def main(cls):
        Service.cliente_criar_admin()
        cls.sidebar()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]

            st.rerun()

IndexUI.main()