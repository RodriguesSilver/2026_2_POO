import streamlit as st
from views import View


class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        if st.button("Entrar"):
            try:
                c = View.cliente_autenticar(email, senha)
                if c is None:
                    st.error("E-mail ou senha inválidos.")
                else:
                    st.session_state["cliente_id"] = c["id"]
                    st.session_state["cliente_nome"] = c["nome"]
                    st.rerun()
            except Exception as erro:
                st.error(erro)
