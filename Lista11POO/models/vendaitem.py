import json

class VendaItem:
    def __init__(self, id, qtd, preco, id_venda, id_produto):
        self.set_id(id)
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.set_id_venda(id_venda)
        self.set_id_produto(id_produto)

    def get_id(self): return self.__id
    def get_qtd(self): return self.__qtd
    def get_preco(self): return self.__preco
    def get_id_venda(self): return self.__id_venda
    def get_id_produto(self): return self.__id_produto

    def set_id(self, id):
        if id < 0: raise ValueError("ID do item não pode ser negativo.")
        self.__id = id

    def set_qtd(self, qtd):
        if qtd <= 0: raise ValueError("Quantidade do item deve ser maior que zero.")
        self.__qtd = int(qtd)

    def set_preco(self, preco):
        if preco < 0: raise ValueError("Preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def set_id_venda(self, id_venda):
        if id_venda is None or id_venda <= 0: raise ValueError("Venda inválida para o item.")
        self.__id_venda = int(id_venda)

    def set_id_produto(self, id_produto):
        if id_produto is None or id_produto <= 0: raise ValueError("Produto inválido para o item.")
        self.__id_produto = int(id_produto)

    def __str__(self):
        return f"{self.__id} - Qtd: {self.__qtd} - R$ {self.__preco:.2f}"

    def to_json(self):
        return {
            "id": self.__id,
            "qtd": self.__qtd,
            "preco": self.__preco,
            "id_venda": self.__id_venda,
            "id_produto": self.__id_produto
        }

    @staticmethod
    def from_json(dic):
        return VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])


class VendaItemDAO:
    __objetos = []

    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        id = 0
        for aux in cls.__objetos:
            if aux.get_id() > id:
                id = aux.get_id()
        obj.set_id(id + 1)
        cls.__objetos.append(obj)
        cls.salvar()

    @classmethod
    def listar(cls):
        cls.abrir()
        return cls.__objetos

    @classmethod
    def listar_id(cls, id):
        cls.abrir()
        for obj in cls.__objetos:
            if obj.get_id() == id:
                return obj
        return None

    @classmethod
    def atualizar(cls, obj):
        aux = cls.listar_id(obj.get_id())
        if aux is not None:
            cls.__objetos.remove(aux)
            cls.__objetos.append(obj)
            cls.salvar()

    @classmethod
    def excluir(cls, obj):
        aux = cls.listar_id(obj.get_id())
        if aux is not None:
            cls.__objetos.remove(aux)
            cls.salvar()

    @classmethod
    def abrir(cls):
        cls.__objetos = []
        try:
            with open("vendaitens.json", mode="r", encoding="utf-8") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    cls.__objetos.append(VendaItem.from_json(dic))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendaitens.json", mode="w", encoding="utf-8") as arquivo:
            json.dump(cls.__objetos, arquivo, default=VendaItem.to_json, indent=4)
