import json


class DAO:
    def __init__(self, arquivo, classe):
        self.__arquivo = arquivo
        self.__classe = classe
        self._objetos = []

    def inserir(self, obj):
        self.__abrir()
        if len(self._objetos) == 0: id = 0
        else: id = (max(self._objetos, key=lambda x:x.id)).id
        obj.id += 1
        self._objetos.append(obj)
        self.__salvar()

    def listar(self):
        self.__abrir()
        return self._objetos

    def listar_id(self, id):
        self.__abrir()
        for obj in self._objetos:
            if obj.id == id: return obj
        return None

    def atualizar(self, obj):
        aux = self.listar_id(obj.id)
        if aux != None:
            self._objetos.remove(aux)
            self._objetos.append(obj)
            self.__salvar()

    def excluir(self, id):
        aux = self.listar_id(id)
        if aux != None:
            self._objetos.remove(aux)
            self.__salvar()

    def __salvar(self):
        with open(self.__arquivo, mode="w") as f:
            json.dump(self._objetos, f, default = self.__classe.to_json())

    def __abrir(self):
        self._objetos = []
        try:
            with open(self.__arquivo, mode="r") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    c = self.__classe.from_json(dic)
                    self._objetos.append(c)
        except FileNotFoundError:
            self._objetos = []
