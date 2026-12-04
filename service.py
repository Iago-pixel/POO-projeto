from models.cliente import Cliente
from models.categoria import Categoria
from models.produto import Produto
from models.venda import Venda
from models.vendaitem import VendaItem
from models.clientedao import ClienteDAO
from models.categoriadao import CategoriaDAO
from models.produtodao import ProdutoDAO
from models.vendadao import VendaDAO
from models.vendaitemdao import VendaItemDAO


class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        obj = Cliente(1, nome, email, fone, senha)
        ClienteDAO().inserir(obj)

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        obj = Cliente(id, nome, email, fone, senha)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        ClienteDAO().excluir(id)

    @staticmethod
    def categoria_inserir(descricao):
        obj = Categoria(1, descricao)
        CategoriaDAO().inserir(obj)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        obj = Categoria(id, descricao)
        CategoriaDAO().atualizar(obj)

    @staticmethod
    def categoria_excluir(id):
        CategoriaDAO().excluir(id)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        obj = Produto(1, descricao, preco, estoque, id_categoria)
        ProdutoDAO().inserir(obj)

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        obj = Produto(id, descricao, preco, estoque, id_categoria)
        ProdutoDAO().atualizar(obj)

    @staticmethod
    def produto_excluir(id):
        ProdutoDAO().excluir(id)

    @classmethod
    def produto_reajustar(cls, percentual):
        porcentagem_do_preco = 100 + percentual
        produtos = ProdutoDAO().listar()
        for produto in produtos:
            preco = produto.preco * (porcentagem_do_preco/100)
            cls.produto_atualizar(produto.id, produto.descricao, preco, produto.estoque, produto.id_categoria)

    @staticmethod
    def venda_inserir(id_cl):
        obj = Venda(1, id_cl)
        VendaDAO().inserir(obj)

    @staticmethod
    def venda_listar():
        return VendaDAO().listar()

    @staticmethod
    def venda_atualizar_total(id, id_cliente, novo_total):
        obj = Venda(id, id_cliente)
        obj.total = novo_total
        VendaDAO().atualizar(obj)

    @classmethod
    def pegar_carrinho(cls, usuario_id):
        vendas = cls.venda_listar()
        for venda in vendas:
            if venda.carrinho:
                return venda
        cls.venda_inserir(usuario_id)
        vendas = cls.venda_listar()
        for venda in vendas:
            if venda.carrinho:
                return venda

    @staticmethod
    def vender_carrinho(id, id_cliente, total):
        obj = Venda(id, id_cliente)
        obj.total = total
        obj.carrinho = False
        VendaDAO().atualizar(obj)

    @staticmethod
    def venda_item_inserir(preco, id_venda, id_produto):
        obj = VendaItem(1, 1, preco, id_venda, id_produto)
        VendaItemDAO().inserir(obj)

    @staticmethod
    def venda_item_listar():
        return VendaItemDAO().listar()

    @staticmethod
    def venda_item_atualizar(id, qtd, preco, id_venda, id_produto):
        obj = VendaItem(id, qtd, preco, id_venda, id_produto)
        VendaItemDAO().atualizar(obj)

    def venda_item_excluir(id):
        VendaItemDAO().excluir(id)

    @classmethod
    def cliente_criar_admin(cls):
        for c in cls.cliente_listar():
            if c.email == "admin": return
        cls.cliente_inserir("admin", "admin", "fone", "1234")

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.email == email and c.senha == senha:
                return {"id": c.id, "nome": c.nome}
        return None