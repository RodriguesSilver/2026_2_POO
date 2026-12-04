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
            if c.get_email() == "admin":
                return
        ClienteDAO.inserir(Cliente(0, "admin", "admin", "0000-0000", "1234"))

    @staticmethod
    def cliente_autenticar(email, senha):
        if not email or not senha:
            raise ValueError("Informe e-mail e senha para entrar.")
        for c in ClienteDAO.listar():
            if c.get_email() == email.strip() and c.get_senha() == senha.strip():
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None

    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        novo = Cliente(0, nome, email, fone, senha)
        for c in ClienteDAO.listar():
            if c.get_email().lower() == novo.get_email().lower():
                raise ValueError("Já existe um cliente cadastrado com este e-mail.")
        ClienteDAO.inserir(novo)

    @staticmethod
    def cliente_listar():
        return ClienteDAO.listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO.listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        if ClienteDAO.listar_id(id) is None:
            raise ValueError("Cliente não encontrado.")
        atualizado = Cliente(id, nome, email, fone, senha)
        for c in ClienteDAO.listar():
            if c.get_id() != id and c.get_email().lower() == atualizado.get_email().lower():
                raise ValueError("Já existe outro cliente cadastrado com este e-mail.")
        ClienteDAO.atualizar(atualizado)

    @staticmethod
    def cliente_excluir(id):
        obj = ClienteDAO.listar_id(id)
        if obj is None:
            raise ValueError("Cliente não encontrado.")
        if obj.get_email() == "admin":
            raise ValueError("Não é permitido excluir o administrador do sistema.")
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id:
                raise ValueError("Não é possível excluir cliente que possui carrinho ou vendas cadastradas.")
        ClienteDAO.excluir(obj)

    @staticmethod
    def categoria_inserir(descricao):
        nova = Categoria(0, descricao)
        for c in CategoriaDAO.listar():
            if c.get_descricao().lower() == nova.get_descricao().lower():
                raise ValueError("Já existe uma categoria cadastrada com esta descrição.")
        CategoriaDAO.inserir(nova)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        if CategoriaDAO.listar_id(id) is None:
            raise ValueError("Categoria não encontrada.")
        atualizada = Categoria(id, descricao)
        for c in CategoriaDAO.listar():
            if c.get_id() != id and c.get_descricao().lower() == atualizada.get_descricao().lower():
                raise ValueError("Já existe outra categoria cadastrada com esta descrição.")
        CategoriaDAO.atualizar(atualizada)

    @staticmethod
    def categoria_excluir(id):
        obj = CategoriaDAO.listar_id(id)
        if obj is None:
            raise ValueError("Categoria não encontrada.")
        for p in ProdutoDAO.listar():
            if p.get_id_categoria() == id:
                raise ValueError("Não é possível excluir categoria com produtos cadastrados.")
        CategoriaDAO.excluir(obj)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria selecionada não existe.")
        novo = Produto(0, descricao, preco, estoque, id_categoria)
        for p in ProdutoDAO.listar():
            if p.get_descricao().lower() == novo.get_descricao().lower():
                raise ValueError("Já existe um produto cadastrado com esta descrição.")
        ProdutoDAO.inserir(novo)

    @staticmethod
    def produto_listar():
        return ProdutoDAO.listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        if ProdutoDAO.listar_id(id) is None:
            raise ValueError("Produto não encontrado.")
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria selecionada não existe.")
        atualizado = Produto(id, descricao, preco, estoque, id_categoria)
        for p in ProdutoDAO.listar():
            if p.get_id() != id and p.get_descricao().lower() == atualizado.get_descricao().lower():
                raise ValueError("Já existe outro produto cadastrado com esta descrição.")
        ProdutoDAO.atualizar(atualizado)

    @staticmethod
    def produto_excluir(id):
        obj = ProdutoDAO.listar_id(id)
        if obj is None:
            raise ValueError("Produto não encontrado.")
        for vi in VendaItemDAO.listar():
            if vi.get_id_produto() == id:
                raise ValueError("Não é possível excluir produto incluído em carrinho ou já vendido.")
        ProdutoDAO.excluir(obj)

    @staticmethod
    def produto_reajustar(percentual):
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual <= -100:
            raise ValueError("O percentual de reajuste não pode reduzir o preço a zero ou valor negativo.")
        produtos = ProdutoDAO.listar()
        if not produtos:
            raise ValueError("Não há produtos cadastrados para reajustar.")
        for p in produtos:
            novo_preco = round(p.get_preco() * (1 + percentual / 100), 2)
            p.set_preco(novo_preco)
            ProdutoDAO.atualizar(p)

    @staticmethod
    def venda_listar():
        return [v for v in VendaDAO.listar() if not v.get_carrinho()]

    @staticmethod
    def venda_listar_cliente(id_cliente):
        return [v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and not v.get_carrinho()]

    @staticmethod
    def vendaitem_listar_venda(id_venda):
        return [vi for vi in VendaItemDAO.listar() if vi.get_id_venda() == id_venda]

    @staticmethod
    def carrinho_visualizar(id_cliente):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho():
                return v
        return None

    @staticmethod
    def carrinho_inserir_produto(id_cliente, id_produto, qtd):
        if qtd <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        prod = ProdutoDAO.listar_id(id_produto)
        if prod is None:
            raise ValueError("Produto não encontrado.")
        if prod.get_estoque() < qtd:
            raise ValueError(f"Estoque insuficiente. Disponível: {prod.get_estoque()} unidade(s).")

        carrinho = View.carrinho_visualizar(id_cliente)
        if carrinho is None:
            carrinho = Venda(0, datetime.now(), True, 0.0, id_cliente)
            VendaDAO.inserir(carrinho)
            carrinho = View.carrinho_visualizar(id_cliente)

        item_existente = None
        for vi in VendaItemDAO.listar():
            if vi.get_id_venda() == carrinho.get_id() and vi.get_id_produto() == id_produto:
                item_existente = vi
                break

        if item_existente is not None:
            nova_qtd = item_existente.get_qtd() + qtd
            if prod.get_estoque() < nova_qtd:
                raise ValueError(f"Estoque insuficiente para acumular no carrinho. Disponível: {prod.get_estoque()}.")
            item_existente.set_qtd(nova_qtd)
            item_existente.set_preco(prod.get_preco())
            VendaItemDAO.atualizar(item_existente)
        else:
            VendaItemDAO.inserir(VendaItem(0, qtd, prod.get_preco(), carrinho.get_id(), id_produto))

        total = sum(
            vi.get_qtd() * vi.get_preco()
            for vi in VendaItemDAO.listar()
            if vi.get_id_venda() == carrinho.get_id()
        )
        carrinho.set_total(total)
        carrinho.set_data(datetime.now())
        VendaDAO.atualizar(carrinho)

    @staticmethod
    def carrinho_esvaziar(id_cliente):
        carrinho = View.carrinho_visualizar(id_cliente)
        if carrinho is None:
            raise ValueError("O carrinho já está vazio.")
        for vi in View.vendaitem_listar_venda(carrinho.get_id()):
            VendaItemDAO.excluir(vi)
        VendaDAO.excluir(carrinho)

    @staticmethod
    def carrinho_comprar(id_cliente):
        carrinho = View.carrinho_visualizar(id_cliente)
        if carrinho is None:
            raise ValueError("Carrinho vazio.")
        itens = View.vendaitem_listar_venda(carrinho.get_id())
        if not itens:
            raise ValueError("Carrinho sem itens.")

        for vi in itens:
            prod = ProdutoDAO.listar_id(vi.get_id_produto())
            if prod is None:
                raise ValueError("Um dos produtos do carrinho não existe mais.")
            if prod.get_estoque() < vi.get_qtd():
                raise ValueError(f"Estoque insuficiente para '{prod.get_descricao()}'. Disponível: {prod.get_estoque()}.")

        total = 0.0
        for vi in itens:
            prod = ProdutoDAO.listar_id(vi.get_id_produto())
            prod.set_estoque(prod.get_estoque() - vi.get_qtd())
            ProdutoDAO.atualizar(prod)
            total += vi.get_qtd() * vi.get_preco()

        carrinho.set_carrinho(False)
        carrinho.set_data(datetime.now())
        carrinho.set_total(total)
        VendaDAO.atualizar(carrinho)
