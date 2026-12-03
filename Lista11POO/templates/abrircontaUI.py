import streamlit as st
from views import View

class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir Conta no Sistema")
        nome = st.text_input("Nome completo")
        email = st.text_input("E-mail")
        fone = st.text_input("Telefone")
        senha = st.text_input("Senha", type="password")
        if st.button("Cadastrar"):
            try:
                View.cliente_inserir(nome, email, fone, senha)
                st.success("Conta criada! Vá para Entrar no Sistema.")
            except Exception as e:
                st.error(str(e))
