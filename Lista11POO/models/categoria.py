import json

class Categoria:
    def __init__(self, id, descricao):
        self.set_id(id)
        self.set_descricao(descricao)

    def get_id(self): return self.__id
    def get_descricao(self): return self.__descricao

    def set_id(self, id):
        if id < 0: raise ValueError("ID da categoria não pode ser negativo.")
        self.__id = id

    def set_descricao(self, descricao):
        if not descricao or not descricao.strip(): raise ValueError("Descrição da categoria não pode ser vazia.")
        self.__descricao = descricao.strip()

    def __str__(self):
        return f"{self.__id} - {self.__descricao}"

    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao}

    @staticmethod
    def from_json(dic):
        return Categoria(dic["id"], dic["descricao"])


class CategoriaDAO:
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
            with open("categorias.json", mode="r", encoding="utf-8") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    cls.__objetos.append(Categoria.from_json(dic))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("categorias.json", mode="w", encoding="utf-8") as arquivo:
            json.dump(cls.__objetos, arquivo, default=Categoria.to_json, indent=4)
