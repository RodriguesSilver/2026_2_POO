from datetime import datetime
from models.cliente import Cliente, ClienteDAO
from models.categoria import Categoria, CategoriaDAO
from models.produto import Produto, ProdutoDAO
from models.venda import Venda, VendaDAO
from models.vendaitem import VendaItem, VendaItemDAO

class View:
    @staticmethod
    def cliente_admin():
        for c in ClienteDAO.listar():
            if c.get_email() == "admin": return
        View.cliente_inserir("Administrador", "admin", "0000-0000", "1234")

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in ClienteDAO.listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome(), "email": c.get_email()}
        return None

    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        if not nome or not email or not senha:
            raise ValueError("Nome, e-mail e senha são obrigatórios.")
        for c in ClienteDAO.listar():
            if c.get_email() == email:
                raise ValueError("E-mail já cadastrado.")
        ClienteDAO.inserir(Cliente(0, nome, email, fone, senha))

    @staticmethod
    def cliente_listar(): return ClienteDAO.listar()
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha): ClienteDAO.atualizar(Cliente(id, nome, email, fone, senha))
    @staticmethod
    def cliente_excluir(id): ClienteDAO.excluir(Cliente(id, "", "", "", ""))

    @staticmethod
    def categoria_inserir(descricao):
        if not descricao: raise ValueError("Descrição obrigatória.")
        CategoriaDAO.inserir(Categoria(0, descricao))
    @staticmethod
    def categoria_listar(): return CategoriaDAO.listar()
    @staticmethod
    def categoria_listar_id(id): return CategoriaDAO.listar_id(id)
    @staticmethod
    def categoria_atualizar(id, descricao): CategoriaDAO.atualizar(Categoria(id, descricao))
    @staticmethod
    def categoria_excluir(id): CategoriaDAO.excluir(Categoria(id, ""))

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        if preco < 0 or estoque < 0: raise ValueError("Preço e estoque não podem ser negativos.")
        ProdutoDAO.inserir(Produto(0, descricao, preco, estoque, id_categoria))
    @staticmethod
    def produto_listar(): return ProdutoDAO.listar()
    @staticmethod
    def produto_listar_id(id): return ProdutoDAO.listar_id(id)
    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria): ProdutoDAO.atualizar(Produto(id, descricao, preco, estoque, id_categoria))
    @staticmethod
    def produto_excluir(id): ProdutoDAO.excluir(Produto(id, "", 0, 0, 0))
    @staticmethod
    def produto_reajustar(percentual):
        for p in ProdutoDAO.listar():
            p.set_preco(round(p.get_preco() * (1 + percentual / 100), 2))
            ProdutoDAO.atualizar(p)

    @staticmethod
    def carrinho_obter_ou_criar(id_cliente):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho(): return v
        nova_venda = Venda(0, datetime.now(), True, 0.0, id_cliente)
        VendaDAO.inserir(nova_venda)
        return nova_venda

    @staticmethod
    def carrinho_inserir_produto(id_cliente, id_produto, qtd):
        produto = ProdutoDAO.listar_id(id_produto)
        if produto is None: raise ValueError("Produto não encontrado.")
        if qtd <= 0 or qtd > produto.get_estoque(): raise ValueError("Quantidade inválida ou superior ao estoque.")
        carrinho = View.carrinho_obter_ou_criar(id_cliente)
        item_existente = None
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == carrinho.get_id() and item.get_id_produto() == id_produto:
                item_existente = item
                break
        if item_existente:
            nova_qtd = item_existente.get_qtd() + qtd
            if nova_qtd > produto.get_estoque(): raise ValueError("Quantidade total excede o estoque disponível.")
            item_existente.set_qtd(nova_qtd)
            item_existente.set_preco(produto.get_preco())
            VendaItemDAO.atualizar(item_existente)
        else:
            VendaItemDAO.inserir(VendaItem(0, qtd, produto.get_preco(), carrinho.get_id(), id_produto))
        View.venda_recalcular_total(carrinho.get_id())

    @staticmethod
    def venda_recalcular_total(id_venda):
        venda = VendaDAO.listar_id(id_venda)
        if venda:
            total = sum(item.get_qtd() * item.get_preco() for item in VendaItemDAO.listar() if item.get_id_venda() == id_venda)
            venda.set_total(round(total, 2))
            VendaDAO.atualizar(venda)

    @staticmethod
    def carrinho_listar_itens(id_cliente):
        carrinho = next((v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and v.get_carrinho()), None)
        if not carrinho: return None, []
        return carrinho, [item for item in VendaItemDAO.listar() if item.get_id_venda() == carrinho.get_id()]

    @staticmethod
    def carrinho_remover_item(id_item, id_cliente):
        item = VendaItemDAO.listar_id(id_item)
        if item:
            id_venda = item.get_id_venda()
            VendaItemDAO.excluir(item)
            View.venda_recalcular_total(id_venda)

    @staticmethod
    def carrinho_comprar(id_cliente):
        carrinho, itens = View.carrinho_listar_itens(id_cliente)
        if not carrinho or not itens: raise ValueError("O carrinho está vazio.")
        for item in itens:
            prod = ProdutoDAO.listar_id(item.get_id_produto())
            if prod is None or prod.get_estoque() < item.get_qtd():
                raise ValueError(f"Estoque insuficiente para o produto ID {item.get_id_produto()}.")
        for item in itens:
            prod = ProdutoDAO.listar_id(item.get_id_produto())
            prod.set_estoque(prod.get_estoque() - item.get_qtd())
            ProdutoDAO.atualizar(prod)
        carrinho.set_carrinho(False)
        carrinho.set_data(datetime.now())
        VendaDAO.atualizar(carrinho)

    @staticmethod
    def vendas_listar_cliente(id_cliente): return [v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and not v.get_carrinho()]
    @staticmethod
    def vendas_listar_todas(): return [v for v in VendaDAO.listar() if not v.get_carrinho()]
    @staticmethod
    def venda_listar_itens(id_venda): return [item for item in VendaItemDAO.listar() if item.get_id_venda() == id_venda]
