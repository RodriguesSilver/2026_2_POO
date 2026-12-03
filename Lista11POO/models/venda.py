import json
from datetime import datetime

class Venda:
    def __init__(self, id, data, carrinho, total, id_cliente):
        self.__id = id
        self.__data = data
        self.__carrinho = carrinho
        self.__total = total
        self.__id_cliente = id_cliente
    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def set_id(self, id): self.__id = id
    def set_data(self, data): self.__data = data
    def set_carrinho(self, carrinho): self.__carrinho = carrinho
    def set_total(self, total): self.__total = total
    def set_id_cliente(self, id_cliente): self.__id_cliente = id_cliente
    def to_json(self):
        return {"id": self.__id, "data": self.__data.strftime("%d/%m/%Y %H:%M"), "carrinho": self.__carrinho, "total": self.__total, "id_cliente": self.__id_cliente}
    @staticmethod
    def from_json(dic):
        return Venda(dic["id"], datetime.strptime(dic["data"], "%d/%m/%Y %H:%M"), dic["carrinho"], dic["total"], dic["id_cliente"])
    def __str__(self):
        status = "Carrinho" if self.__carrinho else "Finalizada"
        return f"Venda {self.__id} - {self.__data.strftime('%d/%m/%Y %H:%M')} - R$ {self.__total:.2f} ({status})"

class VendaDAO:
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
            with open("vendas.json", mode="r", encoding="utf-8") as arquivo:
                for dic in json.load(arquivo):
                    cls.__objetos.append(Venda.from_json(dic))
        except FileNotFoundError:
            pass
    @classmethod
    def salvar(cls):
        with open("vendas.json", mode="w", encoding="utf-8") as arquivo:
            json.dump([x.to_json() for x in cls.__objetos], arquivo, indent=4)
