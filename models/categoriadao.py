from .categoria import Categoria
from .dao import DAO


class CategoriaDAO(DAO):
    def __init__(self):
        super().__init__("categoria.json", Categoria)

    def listar(self):
        objetos = super().listar()
        objetos.sort(key=lambda x: x.descricao)
        return objetos
