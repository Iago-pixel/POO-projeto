class Cliente:
    def __init__(self, id, nome, email, fone, senha, tipo):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        self.senha = senha
        self.tipo = tipo

    @property
    def id(self):
        return self.__id

    @property
    def nome(self):
        return self.__nome

    @property
    def email(self):
        return self.__email

    @property
    def fone(self):
        return self.__fone

    @property
    def senha(self):
        return self.__senha

    @property
    def tipo(self):
        return self.__tipo

    @id.setter
    def id(self, id):
        if id < 1:
            raise ValueError("O valor do id deve ser maior que 0!")
        self.__id = id

    @nome.setter
    def nome(self, n):
        if n == "":
            raise ValueError("O nome é obrigatório!")
        self.__nome = n

    @email.setter
    def email(self, e):
        if e == "":
            raise ValueError("O e-mail é obrigatório!")
        self.__email = e

    @fone.setter
    def fone(self, f):
        if f == "":
            raise ValueError("O telefone é obrigatório!")
        self.__fone = f

    @senha.setter
    def senha(self, s):
        if s == "":
            raise ValueError("A senha é obrigatória!")
        self.__senha = s

    @tipo.setter
    def tipo(self, t):
        if not t in ["admin", "cliente", "entregador"]:
            raise ValueError("Tipo do cliente não é válido!")
        self.__tipo = t

    def __str__(self):
        return f"id {self.id} - {self.nome} - {self.email} - tel. {self.fone} - tipo {self.tipo}"

    def to_json(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "fone": self.fone,
            "senha": self.senha,
            "tipo": self.tipo
        }

    @classmethod
    def from_json(cls, dic):
        return cls(**dic)