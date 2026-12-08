from .venda import Venda
from .dao import DAO


class VendaDAO(DAO):
    def __init__(self):
        super().__init__("venda.json", Venda)
