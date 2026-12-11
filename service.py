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
from models.pedidodao import PedidoDAO
from models.pedido import Pedido


class Service:
    @classmethod
    def cliente_inserir(cls, nome, email, fone, senha, tipo):
        for c in cls.cliente_listar():
            if c.email == email:
                raise ValueError("E-mail já cadastrado!")
        obj = Cliente(1, nome, email, fone, senha, tipo)
        ClienteDAO().inserir(obj)

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @classmethod
    def cliente_atualizar(cls, id, nome, email, fone, senha, tipo):
        for c in cls.cliente_listar():
            if c.email == email and c.id != id:
                raise ValueError("E-mail já cadastrado!")
        obj = Cliente(id, nome, email, fone, senha, tipo)
        ClienteDAO().atualizar(obj)

    @classmethod
    def cliente_excluir(cls, id):
        for venda in cls.venda_listar():
            if venda.id_cliente == id:
                raise Exception("Cliente possui vendas cadastradas!")
        ClienteDAO().excluir(id)

    @classmethod
    def categoria_inserir(cls, descricao):
        for c in cls.categoria_listar():
            if c.descricao == descricao:
                raise ValueError("Descrição já cadastrada!")
        obj = Categoria(1, descricao)
        CategoriaDAO().inserir(obj)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)

    @classmethod
    def categoria_atualizar(cls, id, descricao):
        for c in cls.categoria_listar():
            if c.descricao == descricao and c.id != id:
                raise ValueError("Descrição já cadastrada!")
        obj = Categoria(id, descricao)
        CategoriaDAO().atualizar(obj)

    @classmethod
    def categoria_excluir(cls, id):
        for produto in cls.produto_listar():
            if produto.id_categoria == id:
                raise Exception("Produtos cadastrados nessa categoria!")
        CategoriaDAO().excluir(id)

    @classmethod
    def produto_inserir(cls, descricao, preco, estoque, id_categoria, imagem):
        for produto in cls.produto_listar():
            if produto.descricao == descricao:
                raise ValueError("Descrição já cadastrada!")
        obj = Produto(1, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO().inserir(obj)

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)

    @classmethod
    def produto_atualizar(cls, id, descricao, preco, estoque, id_categoria, imagem):
        for produto in cls.produto_listar():
            if produto.descricao == descricao and produto.id != id:
                raise ValueError("Descrição já cadastrada!")
        obj = Produto(id, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO().atualizar(obj)

    @classmethod
    def produto_excluir(cls, id):
        for item_vendido in cls.venda_item_listar():
            if item_vendido.id_produto == id:
                raise Exception("Produto incluído em carrinho ou venda!")
        ProdutoDAO().excluir(id)

    @classmethod
    def produto_reajustar(cls, percentual):
        if percentual == 0:
            raise ValueError("Percentual não pode ser 0!")
        porcentagem_do_preco = 100 + percentual
        produtos = ProdutoDAO().listar()
        for produto in produtos:
            preco = produto.preco * (porcentagem_do_preco/100)
            cls.produto_atualizar(produto.id, produto.descricao, preco, produto.estoque, produto.id_categoria, produto.imagem)

    @staticmethod
    def venda_inserir(id_cl):
        obj = Venda(1, id_cl)
        VendaDAO().inserir(obj)

    @staticmethod
    def venda_listar():
        return VendaDAO().listar()

    @staticmethod
    def venda_listar_id(id):
        return VendaDAO().listar_id(id)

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

    @classmethod
    def venda_item_inserir(cls, preco, id_venda, id_produto):
        produto = cls.produto_listar_id(id_produto)
        if produto.estoque < 0:
            raise Exception("Estoque do produto é inválido!")
        obj = VendaItem(1, 1, preco, id_venda, id_produto)
        VendaItemDAO().inserir(obj)

    @staticmethod
    def venda_item_listar():
        return VendaItemDAO().listar()

    @classmethod
    def venda_item_atualizar(cls, id, qtd, preco, id_venda, id_produto):
        produto = cls.produto_listar_id(id_produto)
        if produto.estoque < 0:
            raise Exception("Estoque do produto é inválido!")
        obj = VendaItem(id, qtd, preco, id_venda, id_produto)
        VendaItemDAO().atualizar(obj)

    def venda_item_excluir(id):
        VendaItemDAO().excluir(id)

    @classmethod
    def cliente_criar_admin(cls):
        for c in cls.cliente_listar():
            if c.email == "admin": return
        cls.cliente_inserir("admin", "admin", "fone", "1234", "admin")

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.email == email and c.senha == senha:
                return {"id": c.id, "nome": c.nome, "tipo": c.tipo}
        return None

    @staticmethod
    def pedido_listar():
        return PedidoDAO().listar()

    @staticmethod
    def pedido_listar_id(id):
        return PedidoDAO().listar_id(id)

    @classmethod
    def criar_pedido(cls, id_venda):
        for p in cls.pedido_listar():
            if p.id_venda == id_venda:
                raise ValueError("Esse pedido já foi realizado!")
        obj = Pedido(1, "pedido realizado", id_venda, None)
        PedidoDAO().inserir(obj)

    @classmethod
    def enviar_pedido(cls, id_pedido, id_entregador):
        pedido = cls.pedido_listar_id(id_pedido)
        pedido.status = "enviado"
        pedido.id_entregador = id_entregador
        PedidoDAO().atualizar(pedido)

    @classmethod
    def entregar_pedido(cls, id_pedido):
        pedido = cls.pedido_listar_id(id_pedido)
        pedido.status = "entregue"
        PedidoDAO().atualizar(pedido)