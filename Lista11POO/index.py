import streamlit as st
from views import View
from templates.loginUI import LoginUI
from templates.abrircontaUI import AbrirContaUI
from templates.manterclienteUI import ManterClienteUI
from templates.mantercategoriaUI import ManterCategoriaUI
from templates.manterprodutoUI import ManterProdutoUI
from templates.reajustarprecoUI import ReajustarPrecoUI
from templates.listarprodutosUI import ListarProdutosUI
from templates.carrinhoUI import CarrinhoUI
from templates.minhascomprasUI import MinhasComprasUI
from templates.listarvendasUI import ListarVendasUI


class IndexUI:
    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox("Menu", [
            "Cadastro de Categorias",
            "Cadastro de Produtos",
            "Cadastro de Clientes",
            "Reajustar Preço",
            "Listar Vendas"
        ])
        if op == "Cadastro de Categorias": ManterCategoriaUI.main()
        if op == "Cadastro de Produtos": ManterProdutoUI.main()
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Reajustar Preço": ReajustarPrecoUI.main()
        if op == "Listar Vendas": ListarVendasUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox("Menu", [
            "Listar Produtos",
            "Visualizar Carrinho",
            "Minhas Compras"
        ])
        if op == "Listar Produtos": ListarProdutosUI.main()
        if op == "Visualizar Carrinho": CarrinhoUI.main()
        if op == "Minhas Compras": MinhasComprasUI.main()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair do Sistema"):
            del st.session_state["cliente_id"]
            del st.session_state["cliente_nome"]
            st.rerun()

    @staticmethod
    def sidebar():
        if "cliente_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            st.sidebar.write("Bem-vindo(a), " + st.session_state["cliente_nome"])
            if st.session_state["cliente_nome"] == "admin":
                IndexUI.menu_admin()
            else:
                IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()

    @staticmethod
    def main():
        View.cliente_admin()
        IndexUI.sidebar()


IndexUI.main()
