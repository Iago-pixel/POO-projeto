from .cliente import Cliente
from.dao import DAO

class ClienteDAO(DAO):
    def __init__(self):
        super().__init__("cliente.json", Cliente)

    def listar(self):
        objetos = super().listar()
        objetos.sort(key=lambda x: x.nome)
        return objetos
