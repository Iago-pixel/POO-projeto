from .vendaitem import VendaItem
from .dao import DAO


class VendaItemDAO(DAO):
    def __init__(self):
        super().__init__("venda_item.json", VendaItem)
