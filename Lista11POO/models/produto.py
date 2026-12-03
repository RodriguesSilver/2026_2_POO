import json

class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria):
        self.__id = id
        self.__descricao = descricao
        self.__preco = preco
        self.__estoque = estoque
        self.__id_categoria = id_categoria
    def get_id(self): return self.__id
    def get_descricao(self): return self.__descricao
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque
    def get_id_categoria(self): return self.__id_categoria
    def set_id(self, id): self.__id = id
    def set_descricao(self, descricao): self.__descricao = descricao
    def set_preco(self, preco): self.__preco = preco
    def set_estoque(self, estoque): self.__estoque = estoque
    def set_id_categoria(self, id_categoria): self.__id_categoria = id_categoria
    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao, "preco": self.__preco, "estoque": self.__estoque, "id_categoria": self.__id_categoria}
    @staticmethod
    def from_json(dic):
        return Produto(dic["id"], dic["descricao"], dic["preco"], dic["estoque"], dic["id_categoria"])
    def __str__(self):
        return f"{self.__id} - {self.__descricao} - R$ {self.__preco:.2f} (Estoque: {self.__estoque})"

class ProdutoDAO:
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
            with open("produtos.json", mode="r", encoding="utf-8") as arquivo:
                for dic in json.load(arquivo):
                    cls.__objetos.append(Produto.from_json(dic))
        except FileNotFoundError:
            pass
    @classmethod
    def salvar(cls):
        with open("produtos.json", mode="w", encoding="utf-8") as arquivo:
            json.dump([x.to_json() for x in cls.__objetos], arquivo, indent=4)
