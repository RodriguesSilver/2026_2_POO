import streamlit as st
from views import View
from templates.loginUI import LoginUI
from templates.abrircontaUI import AbrirContaUI
from templates.manterclienteUI import ManterClienteUI
from templates.mantercategoriaUI import ManterCategoriaUI
from templates.manterprodutoUI import ManterProdutoUI
from templates.reajustarprecoUI import ReajustarPrecoUI
from templates.listarvendasUI import ListarVendasUI
from templates.listarprodutosUI import ListarProdutosUI
from templates.carrinhoUI import CarrinhoUI
from templates.minhascomprasUI import MinhasComprasUI

class IndexUI:
    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        elif op == "Abrir Conta": AbrirContaUI.main()

    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox("Menu Admin", ["Cadastro de Categorias", "Cadastro de Produtos", "Cadastro de Clientes", "Reajustar Preços", "Listar Vendas"])
        if op == "Cadastro de Categorias": ManterCategoriaUI.main()
        elif op == "Cadastro de Produtos": ManterProdutoUI.main()
        elif op == "Cadastro de Clientes": ManterClienteUI.main()
        elif op == "Reajustar Preços": ReajustarPrecoUI.main()
        elif op == "Listar Vendas": ListarVendasUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox("Menu Cliente", ["Listar Produtos", "Visualizar Carrinho", "Minhas Compras"])
        if op == "Listar Produtos": ListarProdutosUI.main()
        elif op == "Visualizar Carrinho": CarrinhoUI.main()
        elif op == "Minhas Compras": MinhasComprasUI.main()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair do Sistema"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]
            del st.session_state["usuario_email"]
            st.rerun()

    @staticmethod
    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["usuario_email"] == "admin"
            st.sidebar.write(f"Bem-vindo(a), **{st.session_state['usuario_nome']}**!")
            if admin: IndexUI.menu_admin()
            else: IndexUI.menu_cliente()
            st.sidebar.divider()
            IndexUI.sair_do_sistema()

    @staticmethod
    def main():
        View.cliente_admin()
        IndexUI.sidebar()

if __name__ == "__main__":
    IndexUI.main()
