class Pedido:
    def __init__(self, id, status, id_venda, id_entregador):
        self.id = id
        self.status = status
        self.id_venda = id_venda
        self.id_entregador = id_entregador

    @property
    def id(self):
        return self.__id

    @property
    def status(self):
        return self.__status

    @property
    def id_venda(self):
        return self.__id_venda

    @property
    def id_entregador(self):
        return self.__id_entregador

    @id.setter
    def id(self, id):
        if id < 1:
            raise ValueError("Id deve ser maior que 0!")
        self.__id = id

    @status.setter
    def status(self, s):
        if not s in ("pedido realizado", "enviado", "entregue"):
            raise ValueError("Valor de status inválido!")
        self.__status = s

    @id_venda.setter
    def id_venda(self, id_v):
        if id_v < 1:
            raise ValueError("Id da venda deve ser maior que 0!")
        self.__id_venda = id_v

    @id_entregador.setter
    def id_entregador(self, id_e):
        if not id_e == None and id_e < 1:
            raise ValueError("Id do entregador deve ser maior que 0!")
        self.__id_entregador = id_e

    def __str__(self):
        return f"id {self.id} - {self.status} - venda: {self.id_venda} - entregador: {self.id_entregador}"
    
    def to_json(self):
        return {
            "id": self.id,
            "status": self.status,
            "id_venda": self.id_venda,
            "id_entregador": self.id_entregador,
        }
    
    @classmethod
    def from_json(cls, dic):
        return cls(**dic)