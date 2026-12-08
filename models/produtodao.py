from .produto import Produto
from .dao import DAO


class ProdutoDAO(DAO):
    def __init__(self):
        super().__init__("produto.json", Produto)

    def listar(self):
        objetos = super().listar()
        objetos.sort(key=lambda x: x.descricao)
        return objetos
