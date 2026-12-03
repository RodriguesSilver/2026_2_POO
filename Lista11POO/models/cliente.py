import json

class Cliente:
    def __init__(self, id, nome, email, fone, senha):
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__fone = fone
        self.__senha = senha
    def get_id(self): return self.__id
    def get_nome(self): return self.__nome
    def get_email(self): return self.__email
    def get_fone(self): return self.__fone
    def get_senha(self): return self.__senha
    def set_id(self, id): self.__id = id
    def set_nome(self, nome): self.__nome = nome
    def set_email(self, email): self.__email = email
    def set_fone(self, fone): self.__fone = fone
    def set_senha(self, senha): self.__senha = senha
    def to_json(self):
        return {"id": self.__id, "nome": self.__nome, "email": self.__email, "fone": self.__fone, "senha": self.__senha}
    @staticmethod
    def from_json(dic):
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"], dic["senha"])
    def __str__(self):
        return f"{self.__id} - {self.__nome} ({self.__email})"

class ClienteDAO:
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
            with open("clientes.json", mode="r", encoding="utf-8") as arquivo:
                for dic in json.load(arquivo):
                    cls.__objetos.append(Cliente.from_json(dic))
        except FileNotFoundError:
            pass
    @classmethod
    def salvar(cls):
        with open("clientes.json", mode="w", encoding="utf-8") as arquivo:
            json.dump([x.to_json() for x in cls.__objetos], arquivo, indent=4)
