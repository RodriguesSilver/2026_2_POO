import json

class VendaItem:
    def __init__(self, id, qtd, preco, id_venda, id_produto):
        self.__id = id
        self.__qtd = qtd
        self.__preco = preco
        self.__id_venda = id_venda
        self.__id_produto = id_produto
    def get_id(self): return self.__id
    def get_qtd(self): return self.__qtd
    def get_preco(self): return self.__preco
    def get_id_venda(self): return self.__id_venda
    def get_id_produto(self): return self.__id_produto
    def set_id(self, id): self.__id = id
    def set_qtd(self, qtd): self.__qtd = qtd
    def set_preco(self, preco): self.__preco = preco
    def set_id_venda(self, id_venda): self.__id_venda = id_venda
    def set_id_produto(self, id_produto): self.__id_produto = id_produto
    def to_json(self):
        return {"id": self.__id, "qtd": self.__qtd, "preco": self.__preco, "id_venda": self.__id_venda, "id_produto": self.__id_produto}
    @staticmethod
    def from_json(dic):
        return VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])

class VendaItemDAO:
    __objetos = []
    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        id = max([x.get_id() for x in cls.__objetos], default=0) + 1
        obj.set_id(id)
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
            if obj.get_id() == id: return obj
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
                for dic in json.load(arquivo):
                    cls.__objetos.append(VendaItem.from_json(dic))
        except FileNotFoundError:
            pass
    @classmethod
    def salvar(cls):
        with open("vendaitens.json", mode="w", encoding="utf-8") as arquivo:
            json.dump([x.to_json() for x in cls.__objetos], arquivo, indent=4)
