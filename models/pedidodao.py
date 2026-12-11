from .pedido import Pedido
from .dao import DAO


class PedidoDAO(DAO):
    def __init__(self):
        super().__init__("pedido.json", Pedido)