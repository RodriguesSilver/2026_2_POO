import json
from datetime import datetime

class Venda:
    def __init__(self, id, data, carrinho, total, id_cliente):
        self.set_id(id)
        self.set_data(data)
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)

    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente

    def set_id(self, id):
        if id < 0: raise ValueError("ID da venda não pode ser negativo.")
        self.__id = id

    def set_data(self, data):
        if isinstance(data, str):
            dt = datetime.fromisoformat(data)
        elif isinstance(data, datetime):
            dt = data
        else:
            raise ValueError("Data da venda inválida.")
        if dt > datetime.now():
            raise ValueError("Data da venda não pode estar no futuro.")
        self.__data = dt

    def set_carrinho(self, carrinho):
        self.__carrinho = bool(carrinho)

    def set_total(self, total):
        if total < 0: raise ValueError("Total da venda não pode ser negativo.")
        self.__total = float(total)

    def set_id_cliente(self, id_cliente):
        if id_cliente is None or id_cliente <= 0: raise ValueError("Cliente inválido na venda.")
        self.__id_cliente = int(id_cliente)

    def __str__(self):
        return f"{self.__id} - {self.__data.strftime('%d/%m/%Y %H:%M')} - R$ {self.__total:.2f}"

    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data.isoformat(),
            "carrinho": self.__carrinho,
            "total": self.__total,
            "id_cliente": self.__id_cliente
        }

    @staticmethod
    def from_json(dic):
        return Venda(dic["id"], dic["data"], dic["carrinho"], dic["total"], dic["id_cliente"])


class VendaDAO:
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
            with open("vendas.json", mode="r", encoding="utf-8") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    cls.__objetos.append(Venda.from_json(dic))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendas.json", mode="w", encoding="utf-8") as arquivo:
            json.dump(cls.__objetos, arquivo, default=Venda.to_json, indent=4)
